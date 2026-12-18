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
