# ResumeConversationScheduleInput

ResumeConversationScheduleInput 的公开协议结构。 / Public contract for resume conversation schedule input.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**expected_revision** | **int** | 字段 expectedRevision / expected revision field。 | [optional]

## Example

```python
from lingya_agents_sdk.models.resume_conversation_schedule_input import ResumeConversationScheduleInput

# TODO update the JSON string below
json = "{}"
# create an instance of ResumeConversationScheduleInput from a JSON string
resume_conversation_schedule_input_instance = ResumeConversationScheduleInput.from_json(json)
# print the JSON string representation of the object
print(ResumeConversationScheduleInput.to_json())

# convert the object into a dict
resume_conversation_schedule_input_dict = resume_conversation_schedule_input_instance.to_dict()
# create an instance of ResumeConversationScheduleInput from a dict
resume_conversation_schedule_input_from_dict = ResumeConversationScheduleInput.from_dict(resume_conversation_schedule_input_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


