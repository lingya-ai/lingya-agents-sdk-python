# NormalizedMaskBox

NormalizedMaskBox 的公开协议结构。 / Public contract for normalized mask box.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**x** | **float** | 字段 x / x field。 |
**y** | **float** | 字段 y / y field。 |
**width** | **float** | 字段 width / width field。 |
**height** | **float** | 字段 height / height field。 |

## Example

```python
from lingya_agents_sdk.models.normalized_mask_box import NormalizedMaskBox

# TODO update the JSON string below
json = "{}"
# create an instance of NormalizedMaskBox from a JSON string
normalized_mask_box_instance = NormalizedMaskBox.from_json(json)
# print the JSON string representation of the object
print(NormalizedMaskBox.to_json())

# convert the object into a dict
normalized_mask_box_dict = normalized_mask_box_instance.to_dict()
# create an instance of NormalizedMaskBox from a dict
normalized_mask_box_from_dict = NormalizedMaskBox.from_dict(normalized_mask_box_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


