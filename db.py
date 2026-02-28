import boto3

from datetime import datetime

dynamodb = boto3.client("dynamodb")
table = "gorgon-rtt"

def create_table():
    try:
        dynamodb.create_table(
        TableName=table,
        AttributeDefinitions=[
            {'AttributeName': 'timestamp', 'AttributeType': 'S'},
            {'AttributeName': 'rtt', 'AttributeType': 'N'}
            ],
        KeySchema=[
            {'AttributeName': 'timestamp', 'KeyType': 'HASH'},
            {'AttributeName': 'rtt', 'KeyType': 'RANGE'}
            ],
        BillingMode="PAY_PER_REQUEST"
        )
    except Exception as e:
        print(e)

def add_record(timestamp, rtt):
    dynamodb.put_item(
        TableName=table,
        Item={
            'timestamp': {'S': str(timestamp)},
            'rtt': {'N': str(rtt)}
        }
    )
