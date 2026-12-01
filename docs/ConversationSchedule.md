# ConversationSchedule

ConversationSchedule 的公开协议结构。 / Public contract for conversation schedule.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**schedule_uk** | **str** | 字段 scheduleUk / schedule uk field。 |
**kind** | **str** | 字段 kind / kind field。 |
**status** | **str** | 当前状态 / current status。 |
**title** | **str** | 标题 / title。 |
**prompt** | **str** | 字段 prompt / prompt field。 |
**fire_at** | **str** | 字段 fireAt / fire at field。 |
**cron** | **str** | 字段 cron / cron field。 |
**zone** | **str** | 字段 zone / zone field。 |
**next_fire_time** | **datetime** | 字段 nextFireTime / next fire time field。 |
**last_fire_time** | **datetime** | 字段 lastFireTime / last fire time field。 |
**paused_time** | **datetime** | 字段 pausedTime / paused time field。 |
**cancelled_time** | **datetime** | 字段 cancelledTime / cancelled time field。 |
**revision** | **int** | 字段 revision / revision field。 |
**created_time** | **datetime** | 创建时间 / creation time。 |
**last_update_time** | **datetime** | 最后更新时间 / last update time。 |
**last_fire** | [**ConversationScheduleFire**](ConversationScheduleFire.md) | 字段 lastFire / last fire field。 |
**missed_time** | **datetime** | 字段 missedTime / missed time field。 |

## Example

```python
from lingya_agents_sdk.models.conversation_schedule import ConversationSchedule

# TODO update the JSON string below
json = "{}"
# create an instance of ConversationSchedule from a JSON string
conversation_schedule_instance = ConversationSchedule.from_json(json)
# print the JSON string representation of the object
print(ConversationSchedule.to_json())

# convert the object into a dict
conversation_schedule_dict = conversation_schedule_instance.to_dict()
# create an instance of ConversationSchedule from a dict
conversation_schedule_from_dict = ConversationSchedule.from_dict(conversation_schedule_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


