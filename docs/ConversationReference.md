# ConversationReference

ConversationReference 的公开协议结构。 / Public contract for conversation reference.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | 字段 id / id field。 |
**title** | **str** | 标题 / title。 |

## Example

```python
from lingya_agents_sdk.models.conversation_reference import ConversationReference

# TODO update the JSON string below
json = "{}"
# create an instance of ConversationReference from a JSON string
conversation_reference_instance = ConversationReference.from_json(json)
# print the JSON string representation of the object
print(ConversationReference.to_json())

# convert the object into a dict
conversation_reference_dict = conversation_reference_instance.to_dict()
# create an instance of ConversationReference from a dict
conversation_reference_from_dict = ConversationReference.from_dict(conversation_reference_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


