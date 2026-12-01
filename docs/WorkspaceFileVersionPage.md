# WorkspaceFileVersionPage

WorkspaceFileVersionPage 的公开协议结构。 / Public contract for workspace file version page.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**records** | [**List[WorkspaceFileVersion]**](WorkspaceFileVersion.md) | 记录列表 / records。 |
**page** | [**PageInfo**](PageInfo.md) | 分页信息 / page metadata。 |

## Example

```python
from lingya_agents_sdk.models.workspace_file_version_page import WorkspaceFileVersionPage

# TODO update the JSON string below
json = "{}"
# create an instance of WorkspaceFileVersionPage from a JSON string
workspace_file_version_page_instance = WorkspaceFileVersionPage.from_json(json)
# print the JSON string representation of the object
print(WorkspaceFileVersionPage.to_json())

# convert the object into a dict
workspace_file_version_page_dict = workspace_file_version_page_instance.to_dict()
# create an instance of WorkspaceFileVersionPage from a dict
workspace_file_version_page_from_dict = WorkspaceFileVersionPage.from_dict(workspace_file_version_page_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


