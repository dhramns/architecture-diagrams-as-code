"""AWS secure account baseline (matches aws-secure-baseline-terraform)."""

from diagrams import Cluster, Diagram, Edge
from diagrams.aws.cost import Budgets
from diagrams.aws.integration import SNS, Eventbridge
from diagrams.aws.management import Cloudtrail, Cloudwatch, Config
from diagrams.aws.network import NATGateway, PrivateSubnet, PublicSubnet
from diagrams.aws.security import KMS, Guardduty, IAMAccessAnalyzer, IAMRole, SecurityHub
from diagrams.aws.storage import S3
from diagrams.onprem.ci import GithubActions

from diagrams_src.style import GRAPH, NODE, out


def render() -> None:
    with Diagram("AWS Secure Account Baseline", filename=out("aws_secure_baseline"), show=False, graph_attr=GRAPH, node_attr=NODE):
        with Cluster("VPC (2-3 AZs)"):
            pub = PublicSubnet("public subnets")
            priv = PrivateSubnet("private subnets")
            nat = NATGateway("NAT (optional)")
            priv >> nat >> pub
        flow = Cloudwatch("VPC flow logs")
        priv >> Edge(color="gray") >> flow

        with Cluster("Audit logging"):
            trail = Cloudtrail("CloudTrail\nall regions")
            config = Config("AWS Config\n+ 10 rules")
            kms = KMS("CMK (rotated)")
            bucket = S3("audit bucket\nTLS-only, versioned")
            trail >> kms >> bucket
            config >> bucket

        with Cluster("Detection"):
            gd = Guardduty("GuardDuty")
            sh = SecurityHub("Security Hub\nFSBP + CIS")
            aa = IAMAccessAnalyzer("Access Analyzer")

        bus = Eventbridge("EventBridge rules")
        topic = SNS("security alerts")
        budget = Budgets("monthly budget")

        gd >> bus
        sh >> bus
        trail >> Edge(label="root / IAM events", color="firebrick") >> bus
        bus >> Edge(label="input transformer") >> topic
        budget >> topic
        aa >> Edge(style="dotted") >> sh

        gh = GithubActions("GitHub Actions")
        role = IAMRole("deploy role\n(main + environments)")
        gh >> Edge(label="OIDC, no keys", color="darkgreen") >> role


if __name__ == "__main__":
    render()
