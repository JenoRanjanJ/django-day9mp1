# blog/templatetags/query_transform.py
from django import template
from urllib.parse import urlencode

register = template.Library()

@register.simple_tag(takes_context=True)
def query_transform(context, **new_params):
    """
    Return encoded querystring with updated parameters.
    Keeps existing GET params and updates/overrides with new_params.
    Useful to preserve search and filters when paginating.
    Example in template:
    {% query_transform page=page.number %}
    """
    request = context.get("request")
    if not request:
        return urlencode(new_params)
    params = request.GET.copy()
    # Update with provided params (if value None -> remove param)
    for k, v in new_params.items():
        if v is None:
            params.pop(k, None)
        else:
            params[k] = v
    return params.urlencode()
