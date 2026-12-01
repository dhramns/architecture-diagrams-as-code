"""Commit-to-cluster delivery path (matches k8s-gitops-platform)."""

from diagrams import Cluster, Diagram, Edge
from diagrams.k8s.clusterconfig import HPA
from diagrams.k8s.compute import Deploy, Pod
from diagrams.k8s.network import SVC, Ingress, NetworkPolicy
from diagrams.onprem.ci import GithubActions
from diagrams.onprem.container import Docker
from diagrams.onprem.gitops import Argocd
from diagrams.onprem.monitoring import Prometheus
from diagrams.onprem.vcs import Github

from diagrams_src.style import GRAPH, NODE, out


def render() -> None:
    with Diagram("Kubernetes delivery with GitOps", filename=out("k8s_delivery"), show=False, graph_attr=GRAPH, node_attr=NODE):
        repo = Github("git push")

        with Cluster("CI (GitHub Actions)"):
            ci = GithubActions("tests, helm lint,\nkubeconform")
            image = Docker("build + Trivy\nSBOM, provenance")
            kind = GithubActions("kind: helm install,\nhelm test, zero-downtime")
            ci >> image >> kind

        argo = Argocd("Argo CD\nApplicationSet")

        with Cluster("cluster / namespace excuses-prod"):
            ing = Ingress("ingress (TLS)")
            svc = SVC("service")
            netpol = NetworkPolicy("default deny")
            with Cluster("deployment"):
                deploy = Deploy("rolling, maxUnavailable 0")
                pods = [Pod("pod"), Pod("pod"), Pod("pod")]
            hpa = HPA("HPA + PDB")
            ing >> svc >> pods
            deploy - pods
            hpa >> deploy
            netpol - Edge(style="dotted") - svc

        prom = Prometheus("metrics")

        repo >> ci
        kind >> Edge(label="push to GHCR") >> argo
        argo >> Edge(label="sync (dev auto, prod manual)", color="darkgreen") >> deploy
        pods[1] >> Edge(color="gray") >> prom


if __name__ == "__main__":
    render()
