# SubchunkMatch

SubchunkMatch 的公开协议结构。 / Public contract for subchunk match.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** | 字段 id / id field。 |
**score** | **float** | 字段 score / score field。 |
**type** | **str** | 类型判别值 / type discriminator。 |

## Example

```python
from lingya_agents_sdk.models.subchunk_match import SubchunkMatch

# TODO update the JSON string below
json = "{}"
# create an instance of SubchunkMatch from a JSON string
subchunk_match_instance = SubchunkMatch.from_json(json)
# print the JSON string representation of the object
print(SubchunkMatch.to_json())

# convert the object into a dict
subchunk_match_dict = subchunk_match_instance.to_dict()
# create an instance of SubchunkMatch from a dict
subchunk_match_from_dict = SubchunkMatch.from_dict(subchunk_match_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


