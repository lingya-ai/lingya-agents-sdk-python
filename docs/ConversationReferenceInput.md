# ConversationReferenceInput

ConversationReferenceInput 的公开协议结构。 / Public contract for conversation reference input.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | 字段 id / id field。 |
**title** | **str** | 标题 / title。 | [optional]

## Example

```python
from lingya_agents_sdk.models.conversation_reference_input import ConversationReferenceInput

# TODO update the JSON string below
json = "{}"
# create an instance of ConversationReferenceInput from a JSON string
conversation_reference_input_instance = ConversationReferenceInput.from_json(json)
# print the JSON string representation of the object
print(ConversationReferenceInput.to_json())

# convert the object into a dict
conversation_reference_input_dict = conversation_reference_input_instance.to_dict()
# create an instance of ConversationReferenceInput from a dict
conversation_reference_input_from_dict = ConversationReferenceInput.from_dict(conversation_reference_input_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


