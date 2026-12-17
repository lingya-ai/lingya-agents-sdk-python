"""Protocol-level unit tests."""

import json
from pathlib import Path

from lingya_agents_sdk.client import sign_canonical
from lingya_agents_sdk.events import (
    _tool_extension_model,
    decode_ai_chat_brief_event,
    decode_response_model,
    decode_tool_extension,
)
from lingya_agents_sdk.models.ai_chat_brief_event_list import AiChatBriefEventList
from lingya_agents_sdk.models.ai_chat_events_batch import AiChatEventsBatch
from lingya_agents_sdk.models.unknown_ai_chat_brief_event import UnknownAiChatBriefEvent
from lingya_agents_sdk.sse import decode_sse_lines


def test_all_hmac_golden_vectors() -> None:
    fixture = json.loads((Path(__file__).parents[1] / "test-vectors/hmac-v1.json").read_text())
    for case in fixture["cases"]:
        assert sign_canonical(case["secret"], case["canonical"]) == case["signature"]


def test_sse_multiline_and_heartbeat() -> None:
    assert list(decode_sse_lines([": heartbeat", 'data: {"a":', "data: 1}", "", "data: done", ""])) == [
        '{"a":\n1}',
        "done",
    ]


def test_unknown_event_preserves_raw_json() -> None:
    raw = '{"type":"future-event","value":42}'
    event = decode_ai_chat_brief_event(raw)
    assert isinstance(event, UnknownAiChatBriefEvent)
    assert event.type == "future-event"
    assert event.raw_json == raw


def test_every_known_tool_extension_has_an_explicit_model() -> None:
    expected = {
        "planApproval": "PlanApprovalExtensionToolExtension",
        "askUserQuestion": "AskUserQuestionExtensionToolExtension",
        "imageGeneration": "ImageGenerationExtensionToolExtension",
        "sqlQuery": "SqlQueryExtensionToolExtension",
        "sqlQueryResult": "SqlQueryResultExtensionToolExtension",
        "sqlChartResult": "SqlChartResultExtensionToolExtension",
        "mathFormula": "MathFormulaExtensionToolExtension",
        "mathResult": "MathResultExtensionToolExtension",
        "jsRunScript": "JsRunScriptExtensionToolExtension",
        "jsRunScriptResult": "JsRunScriptResultExtensionToolExtension",
        "skillResource": "SkillResourceExtensionToolExtension",
        "taskProgress": "TaskProgressExtensionToolExtension",
        "conversationSchedule": "ConversationScheduleExtensionToolExtension",
        "knowledgeCitation": "KnowledgeCitationExtensionToolExtension",
        "clientToolExecution": "ClientToolExecutionExtensionToolExtension",
    }
    assert {category: _tool_extension_model(category).__name__ for category in expected} == expected


def test_decodes_new_and_updated_events_and_extensions() -> None:
    client_action = decode_ai_chat_brief_event(
        json.dumps(
            {
                "type": "tool-execution-awaiting-client-action",
                "callId": "call-1",
                "toolCallId": "tc-1",
                "toolName": "form_patch_fields",
                "arguments": {"amount": 500},
                "serverNow": "2026-01-15T08:00:00Z",
                "timeoutSeconds": 60,
            }
        )
    )
    assert client_action.type == "tool-execution-awaiting-client-action"
    assert not isinstance(client_action, UnknownAiChatBriefEvent)

    steer = decode_ai_chat_brief_event(
        json.dumps(
            {
                "type": "user-steer",
                "steerMessageId": "msg-2",
                "query": "adjust amount",
                "imageEditIntents": [{"sourcePath": "attachments/a.png", "editMode": "REFERENCE_EDIT"}],
            }
        )
    )
    assert steer.type == "user-steer"
    assert not isinstance(steer, UnknownAiChatBriefEvent)

    awaiting_input = decode_ai_chat_brief_event(
        json.dumps(
            {
                "type": "tool-execution-awaiting-user-input",
                "toolCallId": "tc-2",
                "toolName": "ask_user",
                "questionId": "q-1",
                "question": "Continue?",
                "options": [{"text": "Yes", "recommended": True}],
                "multiple": False,
                "serverNow": None,
                "timeoutSeconds": 30,
            }
        )
    )
    assert awaiting_input.type == "tool-execution-awaiting-user-input"
    assert awaiting_input.server_now is None

    plan_ext = decode_tool_extension(
        json.dumps(
            {
                "category": "planApproval",
                "content": {
                    "previewFileId": 1,
                    "serverNow": "2026-01-01T00:00:00Z",
                    "approvalTimeoutAt": "2026-01-01T00:30:00Z",
                    "approved": False,
                    "feedback": "revise step 2",
                },
                "specialRender": True,
            }
        )
    )
    assert plan_ext.category == "planApproval"
    assert plan_ext.content.approved is False
    assert plan_ext.content.feedback == "revise step 2"

    image_ext = decode_tool_extension(
        json.dumps(
            {
                "category": "imageGeneration",
                "content": {
                    "fileId": 10,
                    "fileIds": [10, 11],
                    "items": [
                        {
                            "fileId": 10,
                            "path": "images/a.png",
                            "fileName": "a.png",
                            "mimeType": "image/png",
                            "width": 512,
                            "height": 512,
                        }
                    ],
                    "capabilities": {
                        "enabled": True,
                        "canReferenceEdit": True,
                        "maxReferenceImages": 4,
                        "regionEditStrategy": "PIXEL_MASK",
                        "supportsLockRegion": True,
                    },
                },
                "specialRender": True,
            }
        )
    )
    assert image_ext.category == "imageGeneration"
    assert image_ext.content.file_ids == [10, 11]

    schedule_ext = decode_tool_extension(
        json.dumps(
            {
                "category": "conversationSchedule",
                "content": {
                    "operation": "CREATE_ONCE",
                    "schedule": {
                        "scheduleUk": "sch-1",
                        "kind": "ONCE",
                        "status": "ENABLED",
                        "title": "Remind",
                        "fireAt": "2026-01-02T09:00:00",
                        "cron": None,
                        "zone": "Asia/Shanghai",
                        "nextFireTime": "2026-01-02T01:00:00Z",
                        "lastFireTime": None,
                        "revision": 1,
                    },
                    "schedules": [],
                    "hasNext": False,
                },
                "specialRender": False,
            }
        )
    )
    assert schedule_ext.category == "conversationSchedule"

    citation_event = decode_ai_chat_brief_event(
        json.dumps(
            {
                "type": "tool-execution",
                "toolId": "tool-1",
                "toolName": "knowledge_search",
                "status": "Success",
                "action": "SEARCH",
                "summary": None,
                "extension": {
                    "category": "knowledgeCitation",
                    "content": [
                        {
                            "type": "CHUNK",
                            "chunkId": 1,
                            "fromSubchunk": False,
                            "matchedSubchunks": [],
                            "score": 0.9,
                            "source": "VECTOR",
                            "referenceId": 1,
                        },
                        {"type": "FUTURE_CITATION", "id": 99},
                    ],
                    "specialRender": False,
                },
            }
        )
    )
    assert citation_event.type == "tool-execution"
    assert citation_event.extension is not None
    assert citation_event.extension.actual_instance.category == "knowledgeCitation"
    assert len(citation_event.extension.actual_instance.content) == 2

    client_tool_ext = decode_tool_extension(
        json.dumps(
            {
                "category": "clientToolExecution",
                "content": {"callId": "call-1", "toolName": "form_patch_fields", "outcome": "SUCCESS", "summary": "ok"},
                "specialRender": False,
            }
        )
    )
    assert client_tool_ext.category == "clientToolExecution"


def test_internal_events_remain_unknown() -> None:
    for event_type in ("chat-client-request", "chat-client-response"):
        raw = json.dumps({"type": event_type})
        decoded = decode_ai_chat_brief_event(raw)
        assert isinstance(decoded, UnknownAiChatBriefEvent)
        assert decoded.type == event_type


def test_unknown_tool_extension_preserves_raw_json() -> None:
    raw = '{"category":"futureTool","value":42}'
    extension = decode_tool_extension(raw)
    assert extension.category == "futureTool"
    assert extension.raw_json == raw


def test_http_event_list_and_batch_decode_known_and_unknown_events() -> None:
    event_list_raw = json.dumps(
        {
            "records": [
                {"type": "user-query", "query": "hi"},
                {"type": "user-steer", "steerMessageId": "m2", "query": "adjust"},
                {
                    "type": "tool-execution",
                    "toolId": "t1",
                    "toolName": "search",
                    "status": "Success",
                    "action": "SEARCH",
                    "extension": {"category": "futureTool", "content": {"x": 1}, "specialRender": False},
                },
                {"type": "future-event", "payload": 42},
            ]
        }
    ).encode("utf-8")
    event_list = decode_response_model(AiChatBriefEventList, event_list_raw)
    assert len(event_list.records) == 4
    assert event_list.records[0].actual_instance is not None
    assert event_list.records[0].actual_instance.type == "user-query"
    assert event_list.records[1].actual_instance is not None
    assert event_list.records[1].actual_instance.type == "user-steer"
    assert event_list.records[2].actual_instance is not None
    assert event_list.records[2].actual_instance.extension is not None
    assert event_list.records[2].actual_instance.extension.actual_instance.category == "futureTool"
    assert isinstance(event_list.records[3].actual_instance, UnknownAiChatBriefEvent)

    batch_raw = json.dumps(
        {
            "records": [
                {
                    "messageId": "m1",
                    "events": [
                        {
                            "type": "tool-execution-awaiting-client-action",
                            "callId": "c1",
                            "toolCallId": "tc1",
                            "toolName": "patch_form",
                            "arguments": {"amount": 500},
                            "timeoutSeconds": 60,
                        },
                        {"type": "future-event", "payload": 7},
                    ],
                }
            ],
            "skipped": [],
        }
    ).encode("utf-8")
    batch = decode_response_model(AiChatEventsBatch, batch_raw)
    assert len(batch.records) == 1
    assert batch.records[0].events[0].actual_instance is not None
    assert batch.records[0].events[0].actual_instance.type == "tool-execution-awaiting-client-action"
    assert isinstance(batch.records[0].events[1].actual_instance, UnknownAiChatBriefEvent)
