import boto3

def lambda_handler(event, context):

    ec2 = boto3.client('ec2')

    response = ec2.describe_instances()

    print("===== EC2 Report =====")

    for reservation in response['Reservations']:
        for instance in reservation['Instances']:

            print("-----------------------------")
            print("Instance ID :", instance['InstanceId'])
            print("State :", instance['State']['Name'])

            if 'PublicIpAddress' in instance:
                print("Public IP :", instance['PublicIpAddress'])
            else:
                print("No Public IP")

    return {
        "statusCode": 200,
        "body": "EC2 Details Retrieved Successfully"
    }