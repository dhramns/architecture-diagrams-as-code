"""Alert to on-call flow (matches azure-monitoring-as-code + azure-alert-relay)."""

from diagrams import Cluster, Diagram, Edge
from diagrams.azure.compute import VM, FunctionApps
from diagrams.azure.monitor import ApplicationInsights, LogAnalyticsWorkspaces, Monitor
from diagrams.azure.security import KeyVaults
from diagrams.onprem.vcs import Github
from diagrams.saas.chat import Discord, Slack, Teams

from diagrams_src.style import GRAPH, NODE, out


def render() -> None:
    with Diagram("Alerting: signal to human", filename=out("alerting_flow"), show=False, graph_attr=GRAPH, node_attr=NODE):
        with Cluster("Signals"):
            vms = VM("VMs (metrics)")
            law = LogAnalyticsWorkspaces("KQL log alerts")

        monitor = Monitor("Alert rules +\naction group")

        with Cluster("azure-alert-relay"):
            fn = FunctionApps("Function\n(common schema)")
            kv = KeyVaults("webhook URLs")
            ai = ApplicationInsights("telemetry")
            kv >> Edge(style="dashed", label="managed identity") >> fn
            fn >> Edge(color="gray") >> ai

        runbooks = Github("runbooks/*.md")

        vms >> monitor
        law >> monitor
        monitor >> Edge(label="webhook") >> fn
        fn >> Teams("Teams")
        fn >> Slack("Slack")
        fn >> Discord("Discord")
        fn >> Edge(style="dotted", label="Runbook button") >> runbooks


if __name__ == "__main__":
    render()
