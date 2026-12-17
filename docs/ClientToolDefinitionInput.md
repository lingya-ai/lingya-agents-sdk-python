# ClientToolDefinitionInput

ClientToolDefinitionInput 的公开协议结构。 / Public contract for client tool definition input.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | 外部工具名称（不含 client__ 前缀，字母开头，长度 1-56）。 / External client tool name without the client__ prefix (starts with a letter, 1-56 chars). |
**description** | **str** | 供模型理解的工具功能描述。 / Human-readable description for the model. |
**input_schema** | **Dict[str, object]** | 工具输入参数的 JSON Schema 对象。 / JSON Schema object describing the tool input parameters. |
**read_only** | **bool** | 是否为只读工具；计划模式下仅允许只读客户端工具。 / Whether the tool is read-only; plan mode permits only read-only client tools. | [optional] [default to False]
**timeout_seconds** | **int** | 等待外部客户端回传结果的超时秒数（5-300，默认 60）。 / Timeout in seconds waiting for the client tool result (5-300, default 60). | [optional] [default to 60]

## Example

```python
from lingya_agents_sdk.models.client_tool_definition_input import ClientToolDefinitionInput

# TODO update the JSON string below
json = "{}"
# create an instance of ClientToolDefinitionInput from a JSON string
client_tool_definition_input_instance = ClientToolDefinitionInput.from_json(json)
# print the JSON string representation of the object
print(ClientToolDefinitionInput.to_json())

# convert the object into a dict
client_tool_definition_input_dict = client_tool_definition_input_instance.to_dict()
# create an instance of ClientToolDefinitionInput from a dict
client_tool_definition_input_from_dict = ClientToolDefinitionInput.from_dict(client_tool_definition_input_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


