"""Serverless URL shortener (matches aws-serverless-api)."""

from diagrams import Cluster, Diagram, Edge
from diagrams.aws.compute import Lambda
from diagrams.aws.database import Dynamodb
from diagrams.aws.integration import SNS
from diagrams.aws.management import Cloudwatch, CloudwatchAlarm
from diagrams.aws.network import APIGateway
from diagrams.onprem.ci import GithubActions
from diagrams.onprem.client import Users
from diagrams.onprem.iac import Terraform

from diagrams_src.style import GRAPH, NODE, out


def render() -> None:
    with Diagram("Serverless URL Shortener", filename=out("serverless_api"), show=False, graph_attr=GRAPH, node_attr=NODE):
        users = Users("clients")

        with Cluster("Runtime"):
            api = APIGateway("HTTP API\nthrottling")
            fn = Lambda("Lambda py3.12\narm64, X-Ray")
            table = Dynamodb("DynamoDB\non-demand, PITR, TTL")

        with Cluster("Operations"):
            logs = Cloudwatch("logs + metrics")
            alarms = CloudwatchAlarm("errors / 5xx / p99")
            topic = SNS("email")

        with Cluster("Delivery"):
            gh = GithubActions("test, apply,\nsmoke test")
            tf = Terraform("Terraform")

        users >> api >> fn >> Edge(label="conditional writes") >> table
        fn >> Edge(color="gray") >> logs >> alarms >> topic
        gh >> Edge(label="OIDC") >> tf >> Edge(style="dashed") >> api


if __name__ == "__main__":
    render()
