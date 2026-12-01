# UpdateConversationScheduleInput

UpdateConversationScheduleInput 的公开协议结构。 / Public contract for update conversation schedule input.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**expected_revision** | **int** | 字段 expectedRevision / expected revision field。 | [optional]
**title** | **str** | 标题 / title。 | [optional]
**prompt** | **str** | 字段 prompt / prompt field。 | [optional]
**fire_at** | **str** | 字段 fireAt / fire at field。 | [optional]
**cron** | **str** | 字段 cron / cron field。 | [optional]

## Example

```python
from lingya_agents_sdk.models.update_conversation_schedule_input import UpdateConversationScheduleInput

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateConversationScheduleInput from a JSON string
update_conversation_schedule_input_instance = UpdateConversationScheduleInput.from_json(json)
# print the JSON string representation of the object
print(UpdateConversationScheduleInput.to_json())

# convert the object into a dict
update_conversation_schedule_input_dict = update_conversation_schedule_input_instance.to_dict()
# create an instance of UpdateConversationScheduleInput from a dict
update_conversation_schedule_input_from_dict = UpdateConversationScheduleInput.from_dict(update_conversation_schedule_input_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


