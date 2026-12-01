# SpeechTranscriptionInput

SpeechTranscriptionInput 的公开协议结构。 / Public contract for speech transcription input.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**file_id** | **int** | 文件 ID / file ID。 |
**asr_config_id** | **int** | 字段 asrConfigId / asr config id field。 | [optional]
**client_request_id** | **str** | 字段 clientRequestId / client request id field。 | [optional]
**audio** | [**SpeechAudioProfile**](SpeechAudioProfile.md) | 字段 audio / audio field。 |
**language** | **str** | 字段 language / language field。 | [optional]
**wait_millis** | **int** | 字段 waitMillis / wait millis field。 | [optional]

## Example

```python
from lingya_agents_sdk.models.speech_transcription_input import SpeechTranscriptionInput

# TODO update the JSON string below
json = "{}"
# create an instance of SpeechTranscriptionInput from a JSON string
speech_transcription_input_instance = SpeechTranscriptionInput.from_json(json)
# print the JSON string representation of the object
print(SpeechTranscriptionInput.to_json())

# convert the object into a dict
speech_transcription_input_dict = speech_transcription_input_instance.to_dict()
# create an instance of SpeechTranscriptionInput from a dict
speech_transcription_input_from_dict = SpeechTranscriptionInput.from_dict(speech_transcription_input_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


