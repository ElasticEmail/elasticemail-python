# InboundFilterType

What a route's filter is compared with. EmailAddress: the recipient address. The filter is one address, or starts with * to match every address ending in the rest (*@example.com is every address at example.com); its domain must be one of the account's domains. Subject: the subject. The filter is the whole subject, or starts and/or ends with * to match subjects ending in, starting with or containing the rest; * alone matches every subject. A subject route only sees mail sent to a domain one of the account's EmailAddress routes matches.

## Enum

* `EMAILADDRESS` (value: `'EmailAddress'`)

* `SUBJECT` (value: `'Subject'`)

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


