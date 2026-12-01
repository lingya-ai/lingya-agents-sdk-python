# Changelog

## 1.1.0 - 2026-12-01

- Contract 1.1.0 covers all 79 OpenAPI-channel operations (was 64).
- Add conversation schedules: `conversations.list_conversation_schedules`, `get_conversation_schedule`, `list_conversation_schedule_fires`, `pause_conversation_schedule`, `resume_conversation_schedule`, `update_conversation_schedule` and `cancel_conversation_schedule`.
- Add `chat.transcribe_speech`, collaboration child reads (`get_collaboration_child_conversation`, `get_collaboration_child_events_batch`, `sync_collaboration_child_messages`), `conversations.get_conversation_execution`, `messages.update_queued_message`, `workspace.list_workspace_file_versions` and `conversations.list_conversation_reference_candidates`.
- Models: `AiChatInput` gains `reference_conversations`, `conversation_group_id` and `client_message_id`; `AgentsConfig` gains `conversation_schedule`, `speech` and `asr_config_id`; `ConversationMessage` gains `execution_started_time`, `terminal_time` and `placement`; `ConversationUserMessage.text` is nullable and gains `reference_conversations`; `WorkspaceFile` gains `content_md5`/`content_sha256` and nullable `mime_type`; `SubagentTask` gains `kind`; `SubagentTaskSync` gains collaboration fields; `GeneratePreSignedUrlInput` gains `metadata`.
- SSE: add the `user-steer` event and `created_time` on `user-query`; `end` gains `conflict_paths` and `created_time`.
- Conversation listing gains the `pinned` filter.

## 1.0.0 - 2026-10-23

- First stable release against contract 1.0.0; the HTTP base path is unchanged.
- Presigned uploads: add `sizeBytes` to `GeneratePreSignedUrlInput` and `uploadMethod`, `formFields`, `maximumBytes` to `GeneratePreSignedUrlOutput`.
- Align models with the server: `ReturnedReference.citationType`, `TaskSummary {id, content, status}`, `WorkspaceFile.fileId`, `WorkspaceNonFileArtifact.htmlPageAuthoringMode`, `AiChatErrorBriefEvent.terminalReason` and `AiChatUserQueryBriefEvent.executionType`.
- Breaking: remove fields the server never returns (`AiChatFileRef.fileName`, `SubagentTask.progressPercent`, stale `TaskProgressExtensionContent` action-target fields).

## 0.7.0 - 2026-10-20

- Preserve unified timeout errors on Python 3.10 as well as newer Python versions.

- Add AsyncAgentsClient, async token callbacks, scoped cancellation/deadlines, owned SSE/WebSocket subscriptions, diagnostics and download metadata; retain the synchronous facade.
- Add identity-bound HMAC/token construction and independent fresh-token callbacks per request; reject token presign, redact provider errors, and disable token retries/redirects.
- Align with contract v0.1.7: add token issuance, goals, groups, conversation summary, message sync and message plan status.
- Correct chat modes, pagination, title metadata responses and dynamic message metadata; remove unavailable sharing and internal model events.

## 0.5.0 - 2026-09-27

- 同步 OpenAPI 契约 v0.1.5，新增异步任务同步及子 Agent 查询、结果和取消接口。
- 更新公开 API 封装与生成模型，使其匹配当前契约结构。

## 0.4.0

- Rename the primary API to `AgentsClient`, `AgentsUserClient`, `ApiError`, and unprefixed group facades.
- Keep the 0.3.x `Lingya*` names as compatibility aliases.
- Rewrite the README as a usage-only bilingual guide.

## 0.3.0

- Bind `channel_id` once and expose all 46 operations through generated, grouped facades.
- Keep generic HTTP helpers as deprecated compatibility APIs until 1.0.
- Generate public method signatures from contract 0.1.3 operation metadata.

## 0.1.2

- 首个 Python SDK：覆盖 46 个 Agents OpenAPI 路由、HMAC-SHA256-V1、SSE 和强类型模型。
- 15 种事件与 12 种工具扩展使用明确类型，未知判别值保留原始 JSON 字符串。
