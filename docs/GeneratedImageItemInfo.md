# GeneratedImageItemInfo

GeneratedImageItemInfo 的公开协议结构。 / Public contract for generated image item info.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**file_id** | **int** | 文件 ID / file ID。 |
**path** | **str** | 字段 path / path field。 |
**file_name** | **str** | 文件名 / file name。 |
**mime_type** | **str** | MIME 类型 / MIME type。 |
**width** | **int** | 字段 width / width field。 | [optional]
**height** | **int** | 字段 height / height field。 | [optional]

## Example

```python
from lingya_agents_sdk.models.generated_image_item_info import GeneratedImageItemInfo

# TODO update the JSON string below
json = "{}"
# create an instance of GeneratedImageItemInfo from a JSON string
generated_image_item_info_instance = GeneratedImageItemInfo.from_json(json)
# print the JSON string representation of the object
print(GeneratedImageItemInfo.to_json())

# convert the object into a dict
generated_image_item_info_dict = generated_image_item_info_instance.to_dict()
# create an instance of GeneratedImageItemInfo from a dict
generated_image_item_info_from_dict = GeneratedImageItemInfo.from_dict(generated_image_item_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


