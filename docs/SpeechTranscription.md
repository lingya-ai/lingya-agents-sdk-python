# SpeechTranscription

SpeechTranscription 的公开协议结构。 / Public contract for speech transcription.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**task_id** | **str** | 异步任务 ID / asynchronous task ID。 |
**state** | **str** | 字段 state / state field。 |
**text** | **str** | 字段 text / text field。 |
**duration_millis** | **int** | 字段 durationMillis / duration millis field。 |
**provider** | **str** | 字段 provider / provider field。 |
**failure_code** | **str** | 字段 failureCode / failure code field。 |
**failure_message** | **str** | 字段 failureMessage / failure message field。 |

## Example

```python
from lingya_agents_sdk.models.speech_transcription import SpeechTranscription

# TODO update the JSON string below
json = "{}"
# create an instance of SpeechTranscription from a JSON string
speech_transcription_instance = SpeechTranscription.from_json(json)
# print the JSON string representation of the object
print(SpeechTranscription.to_json())

# convert the object into a dict
speech_transcription_dict = speech_transcription_instance.to_dict()
# create an instance of SpeechTranscription from a dict
speech_transcription_from_dict = SpeechTranscription.from_dict(speech_transcription_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


