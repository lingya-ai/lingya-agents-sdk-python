# ImageEditIntent

ImageEditIntent 的公开协议结构。 / Public contract for image edit intent.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**source_path** | **str** | 字段 sourcePath / source path field。 |
**source_file_id** | **int** | 字段 sourceFileId / source file id field。 | [optional]
**resolved_source_file_id** | **int** | 字段 resolvedSourceFileId / resolved source file id field。 | [optional]
**source_file_name** | **str** | 字段 sourceFileName / source file name field。 | [optional]
**source_mime_type** | **str** | 字段 sourceMimeType / source mime type field。 | [optional]
**source_file_size** | **int** | 字段 sourceFileSize / source file size field。 | [optional]
**edit_mode** | **str** | 字段 editMode / edit mode field。 | [optional]
**mask_boxes** | [**List[NormalizedMaskBox]**](NormalizedMaskBox.md) | 字段 maskBoxes / mask boxes field。 | [optional]
**mask_file_id** | **int** | 字段 maskFileId / mask file id field。 | [optional]
**mask_path** | **str** | 字段 maskPath / mask path field。 | [optional]
**mask_file_name** | **str** | 字段 maskFileName / mask file name field。 | [optional]
**mask_file_size** | **int** | 字段 maskFileSize / mask file size field。 | [optional]

## Example

```python
from lingya_agents_sdk.models.image_edit_intent import ImageEditIntent

# TODO update the JSON string below
json = "{}"
# create an instance of ImageEditIntent from a JSON string
image_edit_intent_instance = ImageEditIntent.from_json(json)
# print the JSON string representation of the object
print(ImageEditIntent.to_json())

# convert the object into a dict
image_edit_intent_dict = image_edit_intent_instance.to_dict()
# create an instance of ImageEditIntent from a dict
image_edit_intent_from_dict = ImageEditIntent.from_dict(image_edit_intent_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


