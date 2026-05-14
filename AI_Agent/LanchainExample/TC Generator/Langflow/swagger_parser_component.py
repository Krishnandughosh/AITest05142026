"""
Langflow Custom Component — Swagger / OpenAPI Document Parser
------------------------------------------------------------
Drop this file into Langflow's custom components directory or
paste the class body into the Langflow UI "Custom Component" node.

Outputs: list[Document]  (one per endpoint × method)
"""

import json
import yaml
import requests
from pathlib import Path

from langflow.custom import Component
from langflow.inputs import FileInput, StrInput, IntInput
from langflow.template import Output
from langflow.schema import Data
from langchain.schema import Document


class SwaggerParserComponent(Component):
    display_name = "Swagger / OpenAPI Parser"
    description  = (
        "Loads a Swagger / OpenAPI spec from a local file or URL and converts "
        "each endpoint × method into a LangChain Document ready for embedding."
    )
    icon = "file-json"

    inputs = [
        FileInput(
            name="swagger_file",
            display_name="Swagger file (JSON / YAML)",
            file_types=["json", "yaml", "yml"],
            required=False,
            info="Upload your swagger.json or openapi.yaml",
        ),
        StrInput(
            name="swagger_url",
            display_name="Swagger URL (optional)",
            required=False,
            info="e.g. https://petstore.swagger.io/v2/swagger.json",
        ),
        IntInput(
            name="chunk_size",
            display_name="Chunk size",
            value=1000,
            info="Max characters per document chunk sent to the embedder",
        ),
        IntInput(
            name="chunk_overlap",
            display_name="Chunk overlap",
            value=150,
        ),
    ]

    outputs = [
        Output(
            display_name="Documents",
            name="documents",
            method="parse_swagger",
        )
    ]

    # ------------------------------------------------------------------ #
    def parse_swagger(self) -> list[Data]:
        spec = self._load_spec()
        docs = self._spec_to_documents(spec)
        # Wrap as Langflow Data objects
        return [
            Data(text=doc.page_content, data=doc.metadata)
            for doc in docs
        ]

    # ------------------------------------------------------------------ #
    def _load_spec(self) -> dict:
        if self.swagger_url:
            resp = requests.get(self.swagger_url, timeout=30)
            resp.raise_for_status()
            content = resp.text
        elif self.swagger_file:
            content = Path(self.swagger_file).read_text(encoding="utf-8")
        else:
            raise ValueError("Provide either a Swagger file or URL input.")

        try:
            return json.loads(content)
        except json.JSONDecodeError:
            return yaml.safe_load(content)

    def _spec_to_documents(self, spec: dict) -> list[Document]:
        docs   = []
        info   = spec.get("info", {})
        api_title = info.get("title", "API")
        version   = info.get("version", "")

        http_methods = {"get", "post", "put", "patch", "delete", "options", "head"}

        for path, path_item in spec.get("paths", {}).items():
            for method, operation in path_item.items():
                if method.lower() not in http_methods:
                    continue

                lines = [
                    f"API: {api_title} v{version}",
                    f"ENDPOINT: {method.upper()} {path}",
                    f"SUMMARY: {operation.get('summary', 'N/A')}",
                    f"DESCRIPTION: {operation.get('description', 'N/A')}",
                    f"OPERATION_ID: {operation.get('operationId', 'N/A')}",
                    f"TAGS: {', '.join(operation.get('tags', []))}",
                ]

                # Parameters
                params = operation.get("parameters", [])
                if params:
                    lines.append("\nPARAMETERS:")
                    for p in params:
                        req   = "(required)" if p.get("required") else "(optional)"
                        ptype = p.get("schema", {}).get("type", "any")
                        lines.append(
                            f"  - {p.get('name')} [{p.get('in')}] {req}: "
                            f"type={ptype}, desc={p.get('description', '')}"
                        )

                # Request body
                req_body = operation.get("requestBody", {})
                if req_body:
                    lines.append("\nREQUEST BODY:")
                    lines.append(f"  Required: {req_body.get('required', False)}")
                    for media_type, media_obj in req_body.get("content", {}).items():
                        schema = media_obj.get("schema", {})
                        lines.append(f"  Media-Type: {media_type}")
                        lines.append(f"  Schema: {json.dumps(schema)[:500]}")

                # Responses
                responses = operation.get("responses", {})
                if responses:
                    lines.append("\nRESPONSES:")
                    for code, resp in responses.items():
                        lines.append(f"  {code}: {resp.get('description', '')}")

                # Security
                security = operation.get("security", [])
                if security:
                    lines.append(f"\nSECURITY: {security}")

                docs.append(Document(
                    page_content="\n".join(lines),
                    metadata={
                        "path":        path,
                        "method":      method.upper(),
                        "summary":     operation.get("summary", ""),
                        "operationId": operation.get("operationId", ""),
                        "tags":        ", ".join(operation.get("tags", [])),
                    }
                ))

        return docs
