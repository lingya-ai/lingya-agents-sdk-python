# AgentsSpeechConfig

AgentsSpeechConfig 的公开协议结构。 / Public contract for agents speech config.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**asr_config_id** | **int** | 字段 asrConfigId / asr config id field。 |
**provider** | **str** | 字段 provider / provider field。 |
**max_duration_millis** | **int** | 字段 maxDurationMillis / max duration millis field。 |
**max_file_size_bytes** | **int** | 字段 maxFileSizeBytes / max file size bytes field。 |
**supported_languages** | **List[str]** | 字段 supportedLanguages / supported languages field。 |

## Example

```python
from lingya_agents_sdk.models.agents_speech_config import AgentsSpeechConfig

# TODO update the JSON string below
json = "{}"
# create an instance of AgentsSpeechConfig from a JSON string
agents_speech_config_instance = AgentsSpeechConfig.from_json(json)
# print the JSON string representation of the object
print(AgentsSpeechConfig.to_json())

# convert the object into a dict
agents_speech_config_dict = agents_speech_config_instance.to_dict()
# create an instance of AgentsSpeechConfig from a dict
agents_speech_config_from_dict = AgentsSpeechConfig.from_dict(agents_speech_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


