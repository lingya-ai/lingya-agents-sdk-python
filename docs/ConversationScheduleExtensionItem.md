# ConversationScheduleExtensionItem

ConversationScheduleExtensionItem 的公开协议结构。 / Public contract for conversation schedule extension item.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**schedule_uk** | **str** | 字段 scheduleUk / schedule uk field。 |
**kind** | **str** | 字段 kind / kind field。 |
**status** | **str** | 当前状态 / current status。 |
**title** | **str** | 标题 / title。 |
**fire_at** | **str** | 字段 fireAt / fire at field。 | [optional]
**cron** | **str** | 字段 cron / cron field。 | [optional]
**zone** | **str** | 字段 zone / zone field。 |
**next_fire_time** | **str** | 字段 nextFireTime / next fire time field。 | [optional]
**last_fire_time** | **str** | 字段 lastFireTime / last fire time field。 | [optional]
**revision** | **int** | 字段 revision / revision field。 |

## Example

```python
from lingya_agents_sdk.models.conversation_schedule_extension_item import ConversationScheduleExtensionItem

# TODO update the JSON string below
json = "{}"
# create an instance of ConversationScheduleExtensionItem from a JSON string
conversation_schedule_extension_item_instance = ConversationScheduleExtensionItem.from_json(json)
# print the JSON string representation of the object
print(ConversationScheduleExtensionItem.to_json())

# convert the object into a dict
conversation_schedule_extension_item_dict = conversation_schedule_extension_item_instance.to_dict()
# create an instance of ConversationScheduleExtensionItem from a dict
conversation_schedule_extension_item_from_dict = ConversationScheduleExtensionItem.from_dict(conversation_schedule_extension_item_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


