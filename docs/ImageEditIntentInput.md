# ImageEditIntentInput

ImageEditIntentInput 的公开协议结构。 / Public contract for image edit intent input.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**source_path** | **str** | 字段 sourcePath / source path field。 | [optional]
**source_file_id** | **int** | 字段 sourceFileId / source file id field。 | [optional]
**edit_mode** | **str** | 字段 editMode / edit mode field。 | [optional] [default to 'REFERENCE_EDIT']
**mask_boxes** | [**List[NormalizedMaskBox]**](NormalizedMaskBox.md) | 字段 maskBoxes / mask boxes field。 | [optional]
**mask_file_id** | **int** | 字段 maskFileId / mask file id field。 | [optional]

## Example

```python
from lingya_agents_sdk.models.image_edit_intent_input import ImageEditIntentInput

# TODO update the JSON string below
json = "{}"
# create an instance of ImageEditIntentInput from a JSON string
image_edit_intent_input_instance = ImageEditIntentInput.from_json(json)
# print the JSON string representation of the object
print(ImageEditIntentInput.to_json())

# convert the object into a dict
image_edit_intent_input_dict = image_edit_intent_input_instance.to_dict()
# create an instance of ImageEditIntentInput from a dict
image_edit_intent_input_from_dict = ImageEditIntentInput.from_dict(image_edit_intent_input_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


