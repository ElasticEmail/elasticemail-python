# ElasticEmail.TemplatesApi

All URIs are relative to *https://api.elasticemail.com/v5*

Method | HTTP request | Description
------------- | ------------- | -------------
[**templates_by_templatename_delete**](TemplatesApi.md#templates_by_templatename_delete) | **DELETE** /templates/{templateName} | Delete Template
[**templates_by_templatename_get**](TemplatesApi.md#templates_by_templatename_get) | **GET** /templates/{templateName} | Get Template
[**templates_by_templatename_put**](TemplatesApi.md#templates_by_templatename_put) | **PUT** /templates/{templateName} | Update Template
[**templates_categories_list_get**](TemplatesApi.md#templates_categories_list_get) | **GET** /templates/categories/list | List Templates by Category
[**templates_get**](TemplatesApi.md#templates_get) | **GET** /templates | List Templates
[**templates_post**](TemplatesApi.md#templates_post) | **POST** /templates | Add Template


# **templates_by_templatename_delete**
> Api5Envelope templates_by_templatename_delete(template_name, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Delete Template

Permanently deletes one template that is not used by a campaign that is sending or scheduled, or by an automation that has not been deleted. Required Access Level: ModifyTemplates

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.api5_envelope import Api5Envelope
from ElasticEmail.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
# See configuration.py for a list of all supported configuration parameters.
configuration = ElasticEmail.Configuration(
    host = "https://api.elasticemail.com/v5"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: apikey
configuration.api_key['apikey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['apikey'] = 'Bearer'

# Enter a context with an instance of the API client
with ElasticEmail.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ElasticEmail.TemplatesApi(api_client)
    template_name = 'template_name_example' # str | Exact template name.
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Delete Template
        api_response = api_instance.templates_by_templatename_delete(template_name, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of TemplatesApi->templates_by_templatename_delete:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TemplatesApi->templates_by_templatename_delete: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **template_name** | **str**| Exact template name. | 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**Api5Envelope**](Api5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **templates_by_templatename_get**
> TemplateDetailsApi5Envelope templates_by_templatename_get(template_name, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Get Template

Returns the complete definition of one template on this account. Required Access Level: ViewTemplates

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.template_details_api5_envelope import TemplateDetailsApi5Envelope
from ElasticEmail.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
# See configuration.py for a list of all supported configuration parameters.
configuration = ElasticEmail.Configuration(
    host = "https://api.elasticemail.com/v5"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: apikey
configuration.api_key['apikey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['apikey'] = 'Bearer'

# Enter a context with an instance of the API client
with ElasticEmail.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ElasticEmail.TemplatesApi(api_client)
    template_name = 'template_name_example' # str | Exact template name.
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Get Template
        api_response = api_instance.templates_by_templatename_get(template_name, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of TemplatesApi->templates_by_templatename_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TemplatesApi->templates_by_templatename_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **template_name** | **str**| Exact template name. | 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**TemplateDetailsApi5Envelope**](TemplateDetailsApi5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **templates_by_templatename_put**
> TemplateDetailsApi5Envelope templates_by_templatename_put(template_name, template_to_save, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Update Template

Replaces an existing template. This is a full, destructive replacement: fields left out of the request are cleared. The body Name may change the template name. Required Access Level: ModifyTemplates

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.template_details_api5_envelope import TemplateDetailsApi5Envelope
from ElasticEmail.models.template_to_save import TemplateToSave
from ElasticEmail.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
# See configuration.py for a list of all supported configuration parameters.
configuration = ElasticEmail.Configuration(
    host = "https://api.elasticemail.com/v5"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: apikey
configuration.api_key['apikey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['apikey'] = 'Bearer'

# Enter a context with an instance of the API client
with ElasticEmail.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ElasticEmail.TemplatesApi(api_client)
    template_name = 'template_name_example' # str | Exact current template name.
    template_to_save = ElasticEmail.TemplateToSave() # TemplateToSave | Complete replacement definition.
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Update Template
        api_response = api_instance.templates_by_templatename_put(template_name, template_to_save, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of TemplatesApi->templates_by_templatename_put:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TemplatesApi->templates_by_templatename_put: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **template_name** | **str**| Exact current template name. | 
 **template_to_save** | [**TemplateToSave**](TemplateToSave.md)| Complete replacement definition. | 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**TemplateDetailsApi5Envelope**](TemplateDetailsApi5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **templates_categories_list_get**
> TemplateCategoryItemListApi5Envelope templates_categories_list_get(category, template_types=template_types, limit=limit, offset=offset, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

List Templates by Category

Lists account templates, gallery templates and campaign drafts by category. Results are ordered by creation date descending, then account and template identifiers for ties. The combined offset and limit must not exceed 100,000. Gallery and campaign draft entries are summaries and may not be readable through the account template operation. Required Access Level: ViewTemplates

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.template_category_item_list_api5_envelope import TemplateCategoryItemListApi5Envelope
from ElasticEmail.models.template_list_category import TemplateListCategory
from ElasticEmail.models.template_type import TemplateType
from ElasticEmail.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
# See configuration.py for a list of all supported configuration parameters.
configuration = ElasticEmail.Configuration(
    host = "https://api.elasticemail.com/v5"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: apikey
configuration.api_key['apikey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['apikey'] = 'Bearer'

# Enter a context with an instance of the API client
with ElasticEmail.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ElasticEmail.TemplatesApi(api_client)
    category = [ElasticEmail.TemplateListCategory()] # List[TemplateListCategory] | One or more categories to include.
    template_types = [ElasticEmail.TemplateType()] # List[TemplateType] | Editor types to include. Omit for all supported email template types. (optional)
    limit = 50 # int | How many templates to return. (optional) (default to 50)
    offset = 0 # int | How many templates to skip. (optional) (default to 0)
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # List Templates by Category
        api_response = api_instance.templates_categories_list_get(category, template_types=template_types, limit=limit, offset=offset, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of TemplatesApi->templates_categories_list_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TemplatesApi->templates_categories_list_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **category** | [**List[TemplateListCategory]**](TemplateListCategory.md)| One or more categories to include. | 
 **template_types** | [**List[TemplateType]**](TemplateType.md)| Editor types to include. Omit for all supported email template types. | [optional] 
 **limit** | **int**| How many templates to return. | [optional] [default to 50]
 **offset** | **int**| How many templates to skip. | [optional] [default to 0]
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**TemplateCategoryItemListApi5Envelope**](TemplateCategoryItemListApi5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **templates_get**
> TemplateDetailsListApi5Envelope templates_get(scope_type=scope_type, template_types=template_types, limit=limit, offset=offset, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

List Templates

Returns templates in the requested scopes and optional editor types. Without scopes, returns both Personal and Global templates. The response contains summary data; read one template to receive its body. Required Access Level: ViewTemplates

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.template_details_list_api5_envelope import TemplateDetailsListApi5Envelope
from ElasticEmail.models.template_scope import TemplateScope
from ElasticEmail.models.template_type import TemplateType
from ElasticEmail.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
# See configuration.py for a list of all supported configuration parameters.
configuration = ElasticEmail.Configuration(
    host = "https://api.elasticemail.com/v5"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: apikey
configuration.api_key['apikey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['apikey'] = 'Bearer'

# Enter a context with an instance of the API client
with ElasticEmail.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ElasticEmail.TemplatesApi(api_client)
    scope_type = [ElasticEmail.TemplateScope()] # List[TemplateScope] | Scopes to include. Omit to include both Personal and Global. (optional)
    template_types = [ElasticEmail.TemplateType()] # List[TemplateType] | Editor types to include. Omit to include RawHTML, DragDropEditor and TemplateEditor. (optional)
    limit = 50 # int | How many templates to return. (optional) (default to 50)
    offset = 0 # int | How many templates to skip. (optional) (default to 0)
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # List Templates
        api_response = api_instance.templates_get(scope_type=scope_type, template_types=template_types, limit=limit, offset=offset, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of TemplatesApi->templates_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TemplatesApi->templates_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **scope_type** | [**List[TemplateScope]**](TemplateScope.md)| Scopes to include. Omit to include both Personal and Global. | [optional] 
 **template_types** | [**List[TemplateType]**](TemplateType.md)| Editor types to include. Omit to include RawHTML, DragDropEditor and TemplateEditor. | [optional] 
 **limit** | **int**| How many templates to return. | [optional] [default to 50]
 **offset** | **int**| How many templates to skip. | [optional] [default to 0]
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**TemplateDetailsListApi5Envelope**](TemplateDetailsListApi5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **templates_post**
> TemplateDetailsApi5Envelope templates_post(template_to_save, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Add Template

Creates a new email template and returns its complete definition. Required Access Level: ModifyTemplates

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.template_details_api5_envelope import TemplateDetailsApi5Envelope
from ElasticEmail.models.template_to_save import TemplateToSave
from ElasticEmail.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
# See configuration.py for a list of all supported configuration parameters.
configuration = ElasticEmail.Configuration(
    host = "https://api.elasticemail.com/v5"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: apikey
configuration.api_key['apikey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['apikey'] = 'Bearer'

# Enter a context with an instance of the API client
with ElasticEmail.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ElasticEmail.TemplatesApi(api_client)
    template_to_save = ElasticEmail.TemplateToSave() # TemplateToSave | Template definition to create.
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Add Template
        api_response = api_instance.templates_post(template_to_save, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of TemplatesApi->templates_post:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TemplatesApi->templates_post: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **template_to_save** | [**TemplateToSave**](TemplateToSave.md)| Template definition to create. | 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**TemplateDetailsApi5Envelope**](TemplateDetailsApi5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Created |  * Location -  <br>  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

