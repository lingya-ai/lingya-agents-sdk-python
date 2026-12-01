# ConversationScheduleConfig

ConversationScheduleConfig 的公开协议结构。 / Public contract for conversation schedule config.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**supported** | **bool** | 字段 supported / supported field。 |

## Example

```python
from lingya_agents_sdk.models.conversation_schedule_config import ConversationScheduleConfig

# TODO update the JSON string below
json = "{}"
# create an instance of ConversationScheduleConfig from a JSON string
conversation_schedule_config_instance = ConversationScheduleConfig.from_json(json)
# print the JSON string representation of the object
print(ConversationScheduleConfig.to_json())

# convert the object into a dict
conversation_schedule_config_dict = conversation_schedule_config_instance.to_dict()
# create an instance of ConversationScheduleConfig from a dict
conversation_schedule_config_from_dict = ConversationScheduleConfig.from_dict(conversation_schedule_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


