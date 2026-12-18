# VerificationFileDownload

A direct URL for a completed verification ZIP file.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** | Identifier of the completed verification file. | 
**file_name** | **str** | Name suggested to a browser when saving the ZIP file. | 
**content_type** | **str** | Media type of the downloaded file. | 
**download_url** | **str** | Direct URL of the ZIP file. | 

## Example

```python
from ElasticEmail.models.verification_file_download import VerificationFileDownload

# TODO update the JSON string below
json = "{}"
# create an instance of VerificationFileDownload from a JSON string
verification_file_download_instance = VerificationFileDownload.from_json(json)
# print the JSON string representation of the object
print(VerificationFileDownload.to_json())

# convert the object into a dict
verification_file_download_dict = verification_file_download_instance.to_dict()
# create an instance of VerificationFileDownload from a dict
verification_file_download_from_dict = VerificationFileDownload.from_dict(verification_file_download_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


