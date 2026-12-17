# ClientContextInput

ClientContextInput 的公开协议结构。 / Public contract for client context input.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | 宿主上下文类型（如 form、page 等）。 / Host context type (such as form or page). |
**revision** | **str** | 字段 revision / revision field。 | [optional]
**summary** | **str** | 字段 summary / summary field。 | [optional]
**state** | **Dict[str, object]** | 宿主当前结构化状态快照（如表单值与校验错误）。 / Structured host state snapshot (such as form values and validation errors). |

## Example

```python
from lingya_agents_sdk.models.client_context_input import ClientContextInput

# TODO update the JSON string below
json = "{}"
# create an instance of ClientContextInput from a JSON string
client_context_input_instance = ClientContextInput.from_json(json)
# print the JSON string representation of the object
print(ClientContextInput.to_json())

# convert the object into a dict
client_context_input_dict = client_context_input_instance.to_dict()
# create an instance of ClientContextInput from a dict
client_context_input_from_dict = ClientContextInput.from_dict(client_context_input_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


