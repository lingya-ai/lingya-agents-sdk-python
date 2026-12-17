# ImageToolsetFrontendCapabilities

ImageToolsetFrontendCapabilities 的公开协议结构。 / Public contract for image toolset frontend capabilities.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**enabled** | **bool** | 字段 enabled / enabled field。 |
**can_reference_edit** | **bool** | 字段 canReferenceEdit / can reference edit field。 |
**max_reference_images** | **int** | 字段 maxReferenceImages / max reference images field。 |
**region_edit_strategy** | **str** | 字段 regionEditStrategy / region edit strategy field。 |
**supports_lock_region** | **bool** | 字段 supportsLockRegion / supports lock region field。 |

## Example

```python
from lingya_agents_sdk.models.image_toolset_frontend_capabilities import ImageToolsetFrontendCapabilities

# TODO update the JSON string below
json = "{}"
# create an instance of ImageToolsetFrontendCapabilities from a JSON string
image_toolset_frontend_capabilities_instance = ImageToolsetFrontendCapabilities.from_json(json)
# print the JSON string representation of the object
print(ImageToolsetFrontendCapabilities.to_json())

# convert the object into a dict
image_toolset_frontend_capabilities_dict = image_toolset_frontend_capabilities_instance.to_dict()
# create an instance of ImageToolsetFrontendCapabilities from a dict
image_toolset_frontend_capabilities_from_dict = ImageToolsetFrontendCapabilities.from_dict(image_toolset_frontend_capabilities_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


