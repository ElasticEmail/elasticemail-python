# EmailOptions

How an email is sent.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**delay_minutes** | **int** | How many minutes to hold the email before sending it, at most 50400 (35 days). Leave it out to send now. | [optional] 
**pool_name** | **str** | Name of the account&#39;s IP pool to send through. | [optional] 
**channel_name** | **str** | Name of the channel the send is reported under. | [optional] 
**encoding** | [**EmailEncoding**](EmailEncoding.md) |  | [optional] 
**track_opens** | **bool** | Whether opens are tracked. Leave it out for the account&#39;s setting; only some accounts may turn it off. | [optional] 
**track_clicks** | **bool** | Whether clicks are tracked. Leave it out for the account&#39;s setting; only some accounts may turn it off. | [optional] 

## Example

```python
from ElasticEmail.models.email_options import EmailOptions

# TODO update the JSON string below
json = "{}"
# create an instance of EmailOptions from a JSON string
email_options_instance = EmailOptions.from_json(json)
# print the JSON string representation of the object
print(EmailOptions.to_json())

# convert the object into a dict
email_options_dict = email_options_instance.to_dict()
# create an instance of EmailOptions from a dict
email_options_from_dict = EmailOptions.from_dict(email_options_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


