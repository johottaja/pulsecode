import tiktoken
from rest_framework.decorators import api_view
from rest_framework.request import Request
from rest_framework.response import Response

from .encoder import encode, to_string_form

_enc = tiktoken.get_encoding("cl100k_base")


@api_view(["POST"])
def encode_html(request: Request) -> Response:
    html = request.data.get("html", "")
    pulse = encode(html)
    return Response({
        "pulse": pulse,
        "html_tokens": len(_enc.encode(html)),
        "pulse_tokens": len(_enc.encode(to_string_form(pulse))),
    })
