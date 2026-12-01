# CancelConversationScheduleInput

CancelConversationScheduleInput 的公开协议结构。 / Public contract for cancel conversation schedule input.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**reason** | **str** | 字段 reason / reason field。 | [optional]
**expected_revision** | **int** | 字段 expectedRevision / expected revision field。 | [optional]

## Example

```python
from lingya_agents_sdk.models.cancel_conversation_schedule_input import CancelConversationScheduleInput

# TODO update the JSON string below
json = "{}"
# create an instance of CancelConversationScheduleInput from a JSON string
cancel_conversation_schedule_input_instance = CancelConversationScheduleInput.from_json(json)
# print the JSON string representation of the object
print(CancelConversationScheduleInput.to_json())

# convert the object into a dict
cancel_conversation_schedule_input_dict = cancel_conversation_schedule_input_instance.to_dict()
# create an instance of CancelConversationScheduleInput from a dict
cancel_conversation_schedule_input_from_dict = CancelConversationScheduleInput.from_dict(cancel_conversation_schedule_input_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


