# AiChatBriefEvent

AiChatBriefEvent 的公开协议结构。 / Public contract for ai chat brief event.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | 类型判别值 / type discriminator。 |
**query** | **str** | 用户问题 / user query。 |
**attachments** | [**List[MediaAttachment]**](MediaAttachment.md) | 字段 attachments / attachments field。 | [optional]
**image_edit_intents** | [**List[ImageEditIntent]**](ImageEditIntent.md) | 字段 imageEditIntents / image edit intents field。 | [optional]
**execution_type** | **str** | 字段 executionType / execution type field。 | [optional]
**created_time** | **datetime** | 创建时间 / creation time。 | [optional]
**level** | **str** | 字段 level / level field。 |
**warning** | **str** | 字段 warning / warning field。 |
**message** | **str** | 消息正文 / message text。 |
**terminal_reason** | **str** | 字段 terminalReason / terminal reason field。 | [optional]
**tool_id** | **str** | 字段 toolId / tool id field。 |
**tool_name** | **str** | 字段 toolName / tool name field。 |
**status** | **str** | 当前状态 / current status。 |
**action** | **str** | 字段 action / action field。 |
**summary** | **str** | 字段 summary / summary field。 | [optional]
**extension** | [**ToolExtension**](ToolExtension.md) | 字段 extension / extension field。 | [optional]
**tool_call_id** | **str** | 字段 toolCallId / tool call id field。 |
**sub_agent_conversation_id** | **str** | 字段 subAgentConversationId / sub agent conversation id field。 |
**sub_agent_message_id** | **str** | 字段 subAgentMessageId / sub agent message id field。 |
**question_id** | **str** | 字段 questionId / question id field。 |
**question** | **str** | 字段 question / question field。 |
**options** | [**List[AskUserQuestionOption]**](AskUserQuestionOption.md) | 字段 options / options field。 |
**multiple** | **bool** | 字段 multiple / multiple field。 |
**server_now** | **datetime** | 字段 serverNow / server now field。 | [optional]
**timeout_seconds** | **int** | 字段 timeoutSeconds / timeout seconds field。 |
**question_details** | **str** | 字段 questionDetails / question details field。 | [optional]
**call_id** | **str** | 字段 callId / call id field。 |
**arguments** | **Dict[str, object]** | 模型传入客户端工具的结构化参数对象。 / Structured JSON arguments passed by the model to the client tool. |
**steer_message_id** | **str** | 字段 steerMessageId / steer message id field。 |
**reference_conversations** | [**List[ConversationReference]**](ConversationReference.md) | 字段 referenceConversations / reference conversations field。 | [optional]
**execution_time_millis** | **int** | 字段 executionTimeMillis / execution time millis field。 |
**total_usage** | [**EventUsage**](EventUsage.md) | 字段 totalUsage / total usage field。 |
**message_context_usage_ratio** | **float** | 字段 messageContextUsageRatio / message context usage ratio field。 | [optional]
**context_window_usage** | [**ConversationContextUsage**](ConversationContextUsage.md) | 字段 contextWindowUsage / context window usage field。 | [optional]
**artifacts** | [**List[ArtifactInfo]**](ArtifactInfo.md) | 字段 artifacts / artifacts field。 |
**non_file_artifacts** | [**List[WorkspaceNonFileArtifact]**](WorkspaceNonFileArtifact.md) | 字段 nonFileArtifacts / non file artifacts field。 |
**conflict_paths** | **List[str]** | 字段 conflictPaths / conflict paths field。 | [optional]
**knowledge_citations** | [**List[KnowledgeEndCitationItem]**](KnowledgeEndCitationItem.md) | 回合终态权威知识引用白名单 / authoritative knowledge citation whitelist emitted at turn end。 | [optional]
**citation_validation_status** | **str** | 知识引用白名单校验状态（PASSED / NORMALIZED / SANITIZED）；未触发时为 null。 / Knowledge citation whitelist validation status (PASSED / NORMALIZED / SANITIZED); null when not triggered. | [optional]
**invalid_citation_count** | **int** | 本轮检出的非法或幻觉引用数量；未触发时为 null。 / Number of invalid or hallucinated citations detected in this turn; null when not triggered. | [optional]
**raw_json** | **str** | 未识别对象的原始 JSON / raw JSON for an unrecognized object。 |

## Example

```python
from lingya_agents_sdk.models.ai_chat_brief_event import AiChatBriefEvent

# TODO update the JSON string below
json = "{}"
# create an instance of AiChatBriefEvent from a JSON string
ai_chat_brief_event_instance = AiChatBriefEvent.from_json(json)
# print the JSON string representation of the object
print(AiChatBriefEvent.to_json())

# convert the object into a dict
ai_chat_brief_event_dict = ai_chat_brief_event_instance.to_dict()
# create an instance of AiChatBriefEvent from a dict
ai_chat_brief_event_from_dict = AiChatBriefEvent.from_dict(ai_chat_brief_event_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


