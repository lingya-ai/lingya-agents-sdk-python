# AiChatEndBriefEvent

AiChatEndBriefEvent 的公开协议结构。 / Public contract for ai chat end brief event.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | 类型判别值 / type discriminator。 |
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
**created_time** | **datetime** | 创建时间 / creation time。 | [optional]

## Example

```python
from lingya_agents_sdk.models.ai_chat_end_brief_event import AiChatEndBriefEvent

# TODO update the JSON string below
json = "{}"
# create an instance of AiChatEndBriefEvent from a JSON string
ai_chat_end_brief_event_instance = AiChatEndBriefEvent.from_json(json)
# print the JSON string representation of the object
print(AiChatEndBriefEvent.to_json())

# convert the object into a dict
ai_chat_end_brief_event_dict = ai_chat_end_brief_event_instance.to_dict()
# create an instance of AiChatEndBriefEvent from a dict
ai_chat_end_brief_event_from_dict = AiChatEndBriefEvent.from_dict(ai_chat_end_brief_event_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


