# PauseConversationScheduleInput

PauseConversationScheduleInput 的公开协议结构。 / Public contract for pause conversation schedule input.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**reason** | **str** | 字段 reason / reason field。 | [optional]
**expected_revision** | **int** | 字段 expectedRevision / expected revision field。 | [optional]

## Example

```python
from lingya_agents_sdk.models.pause_conversation_schedule_input import PauseConversationScheduleInput

# TODO update the JSON string below
json = "{}"
# create an instance of PauseConversationScheduleInput from a JSON string
pause_conversation_schedule_input_instance = PauseConversationScheduleInput.from_json(json)
# print the JSON string representation of the object
print(PauseConversationScheduleInput.to_json())

# convert the object into a dict
pause_conversation_schedule_input_dict = pause_conversation_schedule_input_instance.to_dict()
# create an instance of PauseConversationScheduleInput from a dict
pause_conversation_schedule_input_from_dict = PauseConversationScheduleInput.from_dict(pause_conversation_schedule_input_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


