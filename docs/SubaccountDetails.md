# SubaccountDetails

A subaccount belonging to the caller's account.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**public_account_id** | **str** | The public identifier of the subaccount. | 
**email** | **str** | The subaccount&#39;s email address. | 
**status** | [**SubaccountStatus**](SubaccountStatus.md) |  | 
**email_credits** | **int** | The number of email credits available to the subaccount. | 
**total_emails_sent** | **int** | The total number of emails sent by the subaccount. | 
**contacts_count** | **int** | The number of contacts stored by the subaccount. | 
**last_activity** | **datetime** | The most recent account activity. | 
**reputation** | **float** | The subaccount&#39;s reputation score. | 
**email_settings** | [**EmailSettings**](EmailSettings.md) |  | 

## Example

```python
from ElasticEmail.models.subaccount_details import SubaccountDetails

# TODO update the JSON string below
json = "{}"
# create an instance of SubaccountDetails from a JSON string
subaccount_details_instance = SubaccountDetails.from_json(json)
# print the JSON string representation of the object
print(SubaccountDetails.to_json())

# convert the object into a dict
subaccount_details_dict = subaccount_details_instance.to_dict()
# create an instance of SubaccountDetails from a dict
subaccount_details_from_dict = SubaccountDetails.from_dict(subaccount_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


