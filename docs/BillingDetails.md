# BillingDetails

Current account balance, pricing, and automatic credit settings.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**credit** | **float** | Current credit in Account for Pay as you go plans.  | [optional] 
**email_credits** | **int** | Amount of email credits | [optional] 
**price_per_email** | **float** | Amount of emails sent from this Account | [optional] 
**account_payment_url** | **str** | URL for making payments. | [optional] 
**auto_credit_status** | **str** | Status of automatic payments configuration. | [optional] 
**auto_credit_level** | **float** | When AutoCreditStatus is Enabled, the credit level that triggers the credit to be recharged. | [optional] 
**auto_credit_amount** | **float** | When AutoCreditStatus is Enabled, the amount of credit to be recharged. | [optional] 

## Example

```python
from ElasticEmail.models.billing_details import BillingDetails

# TODO update the JSON string below
json = "{}"
# create an instance of BillingDetails from a JSON string
billing_details_instance = BillingDetails.from_json(json)
# print the JSON string representation of the object
print(BillingDetails.to_json())

# convert the object into a dict
billing_details_dict = billing_details_instance.to_dict()
# create an instance of BillingDetails from a dict
billing_details_from_dict = BillingDetails.from_dict(billing_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


