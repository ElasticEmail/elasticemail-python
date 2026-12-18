# Add Template

This guide will walk you through the process of adding a new template to your account using the Python library. 

*Required Access Level: ModifyTemplates*

## What's a tempalte?
When using Elastic Email you send emails to your contacts. A single template is a body of  email prepared and saved under given name. Till it's deleted it can be reused to send any number of emails.

## Preparation
Install Python 3.

Install ElasticEmail library.

Eg. run in terminal `pip install ElasticEmail` to install from PyPi repository.

Create a new Python file `snippet.py` and open it in editor of your preference eg. PyCharm (https://www.jetbrains.com/pycharm/download/)

## Let's dig into the code

Put the below code to your file.

Load libraries using below code:

```python
import os
import sys
import ElasticEmail
from ElasticEmail.models.template_to_save import TemplateToSave
from ElasticEmail.models.template_body_part import TemplateBodyPart
from ElasticEmail.models.template_body_type import TemplateBodyType
from ElasticEmail.models.template_scope import TemplateScope
from pprint import pprint
```

Read your API key from the `ELASTICEMAIL_API_KEY` environment variable and stop with a clear message if it isn't set (remember to check a required access level).

Defining the host is optional and defaults to https://api.elasticemail.com/v5

```python
configuration = ElasticEmail.Configuration()
api_key = os.environ.get('ELASTICEMAIL_API_KEY')
if not api_key:
    sys.exit('Set the ELASTICEMAIL_API_KEY environment variable to your Elastic Email API key.')
configuration.api_key['apikey'] = api_key
```

Pass configuration to an api client and make it instance available under `api_client` name:
```
with ElasticEmail.ApiClient(configuration) as api_client:
```

Create an instance of TemplatesApi that will be used to create a new template.

```python
    api_instance = ElasticEmail.TemplatesApi(api_client)
```

Create an object with details about new template:
- Name – name of your template by which it can be identified and used
- Subject – specify default subject for this template
- Body – specify acctual body content eg. in HTML, PlainText or both
- TemplateScope – specify scope, "Personal" template won't be shared, "Global" template can be shared with your sub accounts.

> Find out more by checking our API's documentation: https://elasticemail.com/developers/api-documentation/rest-api#operation/templatesPost


```python
    template_to_save = TemplateToSave(
        Name="My new template",
        Subject="Default subject",
        Body=[
            TemplateBodyPart(
                ContentType=TemplateBodyType("HTML"),
                Content="My template",
                Charset="utf-8",
            ),
        ],
        TemplateScope=TemplateScope("Personal"),
    )
```

Use try & except block to call `templates_post` method from the API to create a template: 

```python
    try:
        api_response = api_instance.templates_post(template_to_save=template_to_save)
        pprint(api_response.data)
    except ElasticEmail.ApiException as e:
        print("Exception when calling TemplatesApi->templates_post: %s %s\n" % (e.status, getattr(e.data, "code", e.body)))
```


## The whole code to copy and paste:

```python
import os
import sys
import ElasticEmail
from ElasticEmail.models.template_to_save import TemplateToSave
from ElasticEmail.models.template_body_part import TemplateBodyPart
from ElasticEmail.models.template_body_type import TemplateBodyType
from ElasticEmail.models.template_scope import TemplateScope
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
configuration = ElasticEmail.Configuration()

# Read the API key from the ELASTICEMAIL_API_KEY environment variable
api_key = os.environ.get('ELASTICEMAIL_API_KEY')
if not api_key:
    sys.exit('Set the ELASTICEMAIL_API_KEY environment variable to your Elastic Email API key.')
configuration.api_key['apikey'] = api_key

"""
Add Template
Example api call that adds a new template.
TemplateScope: "Personal" or "Global"
"""
with ElasticEmail.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ElasticEmail.TemplatesApi(api_client)

    template_to_save = TemplateToSave(
        Name="My new template",
        Subject="Default subject",
        Body=[
            TemplateBodyPart(
                ContentType=TemplateBodyType("HTML"),
                Content="My template",
                Charset="utf-8",
            ),
        ],
        TemplateScope=TemplateScope("Personal"),
    )  # TemplateToSave |

    try:
        api_response = api_instance.templates_post(template_to_save=template_to_save)
        pprint(api_response.data)
    except ElasticEmail.ApiException as e:
        print("Exception when calling TemplatesApi->templates_post: %s %s\n" % (e.status, getattr(e.data, "code", e.body)))
```

## Run the code
Set your API key in the environment, then run the file:
```
export ELASTICEMAIL_API_KEY=...
python3 snippet.py
```
