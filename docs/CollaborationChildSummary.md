# CollaborationChildSummary

CollaborationChildSummary 的公开协议结构。 / Public contract for collaboration child summary.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**kind** | **str** | 字段 kind / kind field。 |
**agent_id** | **str** | 字段 agentId / agent id field。 |
**parent_conversation_id** | **str** | 字段 parentConversationId / parent conversation id field。 |
**title** | **str** | 标题 / title。 |
**lifecycle** | **str** | 字段 lifecycle / lifecycle field。 |
**dispatch_paused** | **bool** | 字段 dispatchPaused / dispatch paused field。 |
**pause_reason** | **str** | 字段 pauseReason / pause reason field。 |
**execution_state** | **str** | 字段 executionState / execution state field。 |
**queued_message_count** | **int** | 字段 queuedMessageCount / queued message count field。 |
**latest_run_id** | **str** | 字段 latestRunId / latest run id field。 |
**last_update_time** | **datetime** | 最后更新时间 / last update time。 |

## Example

```python
from lingya_agents_sdk.models.collaboration_child_summary import CollaborationChildSummary

# TODO update the JSON string below
json = "{}"
# create an instance of CollaborationChildSummary from a JSON string
collaboration_child_summary_instance = CollaborationChildSummary.from_json(json)
# print the JSON string representation of the object
print(CollaborationChildSummary.to_json())

# convert the object into a dict
collaboration_child_summary_dict = collaboration_child_summary_instance.to_dict()
# create an instance of CollaborationChildSummary from a dict
collaboration_child_summary_from_dict = CollaborationChildSummary.from_dict(collaboration_child_summary_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


