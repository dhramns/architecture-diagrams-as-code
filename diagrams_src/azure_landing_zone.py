"""Hub-and-spoke Azure landing zone (matches azure-landing-zone-terraform)."""

from diagrams import Cluster, Diagram, Edge
from diagrams.azure.compute import VM
from diagrams.azure.managementgovernance import CostManagementAndBilling, Policy
from diagrams.azure.monitor import LogAnalyticsWorkspaces
from diagrams.azure.network import Firewall, NetworkSecurityGroupsClassic, VirtualNetworks
from diagrams.azure.networking import Bastions
from diagrams.azure.security import MicrosoftDefenderForCloud

from diagrams_src.style import GRAPH, NODE, out


def render() -> None:
    with Diagram("Azure Landing Zone - hub and spoke", filename=out("azure_landing_zone"), show=False, graph_attr=GRAPH, node_attr=NODE):
        with Cluster("Governance (subscription scope)"):
            policy = Policy("Allowed locations\nRequired tags")
            defender = MicrosoftDefenderForCloud("Defender plans")
            budget = CostManagementAndBilling("Budget 50/80/100%")

        with Cluster("rg-management"):
            law = LogAnalyticsWorkspaces("Log Analytics")

        with Cluster("rg-connectivity"):
            hub = VirtualNetworks("Hub VNet")
            fw = Firewall("Azure Firewall")
            bas = Bastions("Bastion")
            hub - fw
            hub - bas

        with Cluster("rg-app (spoke)"):
            app_vnet = VirtualNetworks("Spoke VNet")
            app_nsg = NetworkSecurityGroupsClassic("NSG per subnet")
            web = VM("web / api")
            app_vnet - app_nsg - web

        with Cluster("rg-data (spoke)"):
            data_vnet = VirtualNetworks("Spoke VNet")
            data_nsg = NetworkSecurityGroupsClassic("NSG per subnet")
            data_vnet - data_nsg

        app_vnet >> Edge(label="peering", style="dashed") >> hub
        data_vnet >> Edge(label="peering", style="dashed") >> hub
        web >> Edge(label="0.0.0.0/0", color="firebrick") >> fw
        fw >> Edge(label="diagnostics", color="gray") >> law
        policy >> Edge(style="dotted", color="gray") >> app_vnet
        defender >> Edge(style="dotted", color="gray") >> law
        budget >> Edge(style="invis") >> law


if __name__ == "__main__":
    render()
