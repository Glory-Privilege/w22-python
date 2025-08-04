import boto3

ec2 = boto3.client('ec2', region_name="us-east-1")
_iam = boto3.client('iam')
_s3 = boto3.client('s3')
dev_filter = {'Name': 'tag:env', 'Values': ['dev']}
qa_filter = {'Name': 'tag:env', 'Values': ['qa']}
prod_filter = {'Name': 'tag:env', 'Values': ['prod']}
stopped_instance = {'Name': 'instance-state-name' , 'Values' : ['stopped']}
instance_type_filter = {'Name': 'instance-type' , 'Values' : ['t2.micro']}

""" This listing the ec2 instances"""

def stopInstance(instance_list):
    try:
        ec2.stop_instances(InstanceIds=instance_list)
    except Exception as e:
        print(f"Error: {e}")