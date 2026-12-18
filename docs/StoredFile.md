# StoredFile

Metadata for a file stored on the account.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**file_name** | **str** | Name used to identify the file. | 
**size** | **int** | File size in bytes, when known. | [optional] 
**date_added** | **datetime** | When the file was added. | 
**expiration_date** | **datetime** | When the file expires, or null when no expiry is set. | [optional] 
**content_type** | **str** | Media type of the stored file. | [optional] 

## Example

```python
from ElasticEmail.models.stored_file import StoredFile

# TODO update the JSON string below
json = "{}"
# create an instance of StoredFile from a JSON string
stored_file_instance = StoredFile.from_json(json)
# print the JSON string representation of the object
print(StoredFile.to_json())

# convert the object into a dict
stored_file_dict = stored_file_instance.to_dict()
# create an instance of StoredFile from a dict
stored_file_from_dict = StoredFile.from_dict(stored_file_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


