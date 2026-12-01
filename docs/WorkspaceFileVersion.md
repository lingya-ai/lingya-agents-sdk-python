# WorkspaceFileVersion

WorkspaceFileVersion 的公开协议结构。 / Public contract for workspace file version.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**file_id** | **int** | 文件 ID / file ID。 |
**workspace_version_id** | **str** | 字段 workspaceVersionId / workspace version id field。 |
**version_number** | **int** | 字段 versionNumber / version number field。 |
**change_type** | **str** | 字段 changeType / change type field。 |
**size** | **int** | 大小（字节）或分页容量 / byte size or page size。 |
**file_name** | **str** | 文件名 / file name。 |
**mime_type** | **str** | MIME 类型 / MIME type。 |
**content_md5** | **str** | 字段 contentMd5 / content md5 field。 |
**content_sha256** | **str** | 字段 contentSha256 / content sha256 field。 |
**committed_time** | **datetime** | 字段 committedTime / committed time field。 |
**source_message_id** | **str** | 字段 sourceMessageId / source message id field。 |
**source_conversation_id** | **str** | 字段 sourceConversationId / source conversation id field。 |
**last_tool_call_id** | **str** | 字段 lastToolCallId / last tool call id field。 |

## Example

```python
from lingya_agents_sdk.models.workspace_file_version import WorkspaceFileVersion

# TODO update the JSON string below
json = "{}"
# create an instance of WorkspaceFileVersion from a JSON string
workspace_file_version_instance = WorkspaceFileVersion.from_json(json)
# print the JSON string representation of the object
print(WorkspaceFileVersion.to_json())

# convert the object into a dict
workspace_file_version_dict = workspace_file_version_instance.to_dict()
# create an instance of WorkspaceFileVersion from a dict
workspace_file_version_from_dict = WorkspaceFileVersion.from_dict(workspace_file_version_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


