# SendingDetails

Customer-visible sending configuration.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**delivery_reason** | **str** | Why your clients are receiving your emails. | [optional] 
**smtp** | **str** | Address of SMTP server. | [optional] 
**smtp_alternative** | **str** | Address of alternative SMTP server. | [optional] 
**daily_send_limit** | **int** | Amount of emails Account can send daily | [optional] 
**link_tracking** | **bool** | True, if you have enabled link tracking. Otherwise, false | [optional] 
**content_transfer_encoding** | **str** | Type of content encoding | [optional] 

## Example

```python
from ElasticEmail.models.sending_details import SendingDetails

# TODO update the JSON string below
json = "{}"
# create an instance of SendingDetails from a JSON string
sending_details_instance = SendingDetails.from_json(json)
# print the JSON string representation of the object
print(SendingDetails.to_json())

# convert the object into a dict
sending_details_dict = sending_details_instance.to_dict()
# create an instance of SendingDetails from a dict
sending_details_from_dict = SendingDetails.from_dict(sending_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


