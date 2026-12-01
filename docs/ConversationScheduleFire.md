# ConversationScheduleFire

ConversationScheduleFire 的公开协议结构。 / Public contract for conversation schedule fire.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**fire_uk** | **str** | 字段 fireUk / fire uk field。 |
**scheduled_fire_time** | **datetime** | 字段 scheduledFireTime / scheduled fire time field。 |
**late_seconds** | **int** | 字段 lateSeconds / late seconds field。 |
**wake_mode** | **str** | 字段 wakeMode / wake mode field。 |
**wake_mode_source** | **str** | 字段 wakeModeSource / wake mode source field。 |
**wake_delivered_time** | **datetime** | 字段 wakeDeliveredTime / wake delivered time field。 |
**status** | **str** | 当前状态 / current status。 |
**error_message** | **str** | 字段 errorMessage / error message field。 |
**created_time** | **datetime** | 创建时间 / creation time。 |

## Example

```python
from lingya_agents_sdk.models.conversation_schedule_fire import ConversationScheduleFire

# TODO update the JSON string below
json = "{}"
# create an instance of ConversationScheduleFire from a JSON string
conversation_schedule_fire_instance = ConversationScheduleFire.from_json(json)
# print the JSON string representation of the object
print(ConversationScheduleFire.to_json())

# convert the object into a dict
conversation_schedule_fire_dict = conversation_schedule_fire_instance.to_dict()
# create an instance of ConversationScheduleFire from a dict
conversation_schedule_fire_from_dict = ConversationScheduleFire.from_dict(conversation_schedule_fire_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


