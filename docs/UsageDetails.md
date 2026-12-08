# UsageDetails

Sending and email-verification usage totals.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**reputation** | **float** | Numeric reputation | [optional] 
**total_emails_sent** | **int** | Amount of emails sent from this Account | [optional] 
**monthly_emails_sent** | **int** | Amount of emails sent from this Account | [optional] 
**verified_emails** | **int** |  | [optional] 
**verification_limit** | **int** |  | [optional] 

## Example

```python
from ElasticEmail.models.usage_details import UsageDetails

# TODO update the JSON string below
json = "{}"
# create an instance of UsageDetails from a JSON string
usage_details_instance = UsageDetails.from_json(json)
# print the JSON string representation of the object
print(UsageDetails.to_json())

# convert the object into a dict
usage_details_dict = usage_details_instance.to_dict()
# create an instance of UsageDetails from a dict
usage_details_from_dict = UsageDetails.from_dict(usage_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


