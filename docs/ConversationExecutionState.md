# ConversationExecutionState

ConversationExecutionState 的公开协议结构。 / Public contract for conversation execution state.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**state** | **str** | 字段 state / state field。 |
**epoch** | **int** | 字段 epoch / epoch field。 |
**message_id** | **str** | 消息 ID / message ID。 |
**user_action_required** | **bool** | 字段 userActionRequired / user action required field。 |
**user_action_tool_name** | **str** | 字段 userActionToolName / user action tool name field。 |
**terminal_reason** | **str** | 字段 terminalReason / terminal reason field。 |
**heartbeat_time** | **datetime** | 字段 heartbeatTime / heartbeat time field。 |

## Example

```python
from lingya_agents_sdk.models.conversation_execution_state import ConversationExecutionState

# TODO update the JSON string below
json = "{}"
# create an instance of ConversationExecutionState from a JSON string
conversation_execution_state_instance = ConversationExecutionState.from_json(json)
# print the JSON string representation of the object
print(ConversationExecutionState.to_json())

# convert the object into a dict
conversation_execution_state_dict = conversation_execution_state_instance.to_dict()
# create an instance of ConversationExecutionState from a dict
conversation_execution_state_from_dict = ConversationExecutionState.from_dict(conversation_execution_state_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


