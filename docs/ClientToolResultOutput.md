# ClientToolResultOutput

ClientToolResultOutput 的公开协议结构。 / Public contract for client tool result output.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**accepted** | **bool** | 结果是否被原子接收并唤醒等待线程。 / Whether the result was atomically accepted and resumed execution. |
**code** | **str** | 业务结果码。 / Business result code. |
**message** | **str** | 消息正文 / message text。 | [optional]

## Example

```python
from lingya_agents_sdk.models.client_tool_result_output import ClientToolResultOutput

# TODO update the JSON string below
json = "{}"
# create an instance of ClientToolResultOutput from a JSON string
client_tool_result_output_instance = ClientToolResultOutput.from_json(json)
# print the JSON string representation of the object
print(ClientToolResultOutput.to_json())

# convert the object into a dict
client_tool_result_output_dict = client_tool_result_output_instance.to_dict()
# create an instance of ClientToolResultOutput from a dict
client_tool_result_output_from_dict = ClientToolResultOutput.from_dict(client_tool_result_output_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


