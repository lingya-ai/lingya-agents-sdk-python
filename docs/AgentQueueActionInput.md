# AgentQueueActionInput

AgentQueueActionInput 的公开协议结构。 / Public contract for agent queue action input.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**action** | **str** | 字段 action / action field。 |

## Example

```python
from lingya_agents_sdk.models.agent_queue_action_input import AgentQueueActionInput

# TODO update the JSON string below
json = "{}"
# create an instance of AgentQueueActionInput from a JSON string
agent_queue_action_input_instance = AgentQueueActionInput.from_json(json)
# print the JSON string representation of the object
print(AgentQueueActionInput.to_json())

# convert the object into a dict
agent_queue_action_input_dict = agent_queue_action_input_instance.to_dict()
# create an instance of AgentQueueActionInput from a dict
agent_queue_action_input_from_dict = AgentQueueActionInput.from_dict(agent_queue_action_input_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


