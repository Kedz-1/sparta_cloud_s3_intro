import boto3
import os
from io import StringIO
import pandas as pd
import csv
#from python-dotenv import dotenv


# def create_bucket():

# def list_buckets():

#     s3_client = boto3.client('s3')

#     buckets = s3_client.list_buckets()

#     return buckets

# print(list_buckets())


# def create_bucket(bucket, region):

#     s3_client = boto3.client('s3')

#     response = s3_client.create_bucket(Bucket =bucket, CreateBucketConfiguration={'LocationConstraint':region})

#     return response

# print(create_bucket('se-khadar-bucket', 'eu-west-1'))


# def create_object():

#     s3_client = boto3.client('s3')

#     response = s3_client.put_object(Bucket ='se-khadar-bucket', Key='se-khadar-object', Body= 'this is my first object')

#     return response

# print(create_object())

# def read_my_object(bucket, key):
#     s3_client = boto3.client('s3')

#     response = s3_client.get_object(Bucket=bucket, Key=key)

#     return response

# print(read_my_object('se-khadar-bucket', 'se-khadar-object'))

# def read_object(bucket, key):

#     s3_client = boto3.client('s3')

#     response = s3_client.get_object(Bucket=bucket, Key=key)

#     return response['Body']

# print(read_object('data-eng-resources', 'data/oliver_second_upload.json'))


# def delete_bucket(bucket):

#     s3_client = boto3.client('s3') 

#     response = s3_client.delete_bucket(Bucket=bucket)

#     return response

# print(delete_bucket('se-khadar-bucket'))



'''
Note: If you cannot create your own bucket, use the "data-eng-resources" bucket. Make sure to use the naming convention "se-data-folder/..." when you upload data.

Do not try to delete the bucket!

- Create a bucket with boto3
- Read data from the "data-eng-resources" bucket
- Upload data to your bucket
- Delete data from your bucket
- Delete your bucket (if you were able to make your own)
'''



# 4. Bonus: Basic ETL

# Using Python and Boto3

# - Extract: Read raw fish market data from "python" area of the bucket (https://eu-central-1.console.aws.amazon.com/s3/buckets/data-eng-resources?region=eu-central-1&prefix=python/&showversions=false)

# - Transform: Aggregate the dataset by fish species and compute average values for: weight, length, height, width

# Load: Save the transformed dataset back into S3 under the path:
# "data-eng-resources/se-data-folder/fish/your-name"

def read_fish_data(bucket, key, region):

    s3_client = boto3.client('s3')

    response = s3_client.get_object(Bucket=bucket, Key=key)

    # utf-8-sig removes BOM if it exists (was returning "\ufeffSpecies")
    data = response['Body'].read().decode('utf-8-sig')

    #df = pd.read_csv(StringIO(data))

    return data

# print(read_fish_data('data-eng-resources', 'python/fish-market.csv', 'eu-west-1'))


# - Transform: Aggregate the dataset by fish species and compute average values for: weight, length1,2,3, height, width

# def transform_fish_data(bucket, key, region):
#     data = read_fish_data(bucket, key, region)

#     content = StringIO(data)
#     #content = data
    
#     reader = csv.DictReader(content)

#     print(reader.fieldnames)
#     for row in reader:
#         print(row['Length1'])

#     return reader


def transform_fish_data(bucket, key, region):

    data = read_fish_data(bucket, key, region)

    df = pd.read_csv(StringIO(data))

    # reset_index() sorts the formating out for species and gives it a column
    result = (
        df.groupby('Species').agg(
            AverageWeight=("Weight", "mean"),
            AverageLength=("Length1", "mean"),
            AverageHeight=("Height", "mean"),
            AverageWidth=("Width", "mean")
        ).round(2).reset_index()
    )
    
    return result

#print(transform_fish_data('data-eng-resources', 'python/fish-market.csv', 'eu-west-1'))

df = transform_fish_data('data-eng-resources', 'python/fish-market.csv', 'eu-west-1')

# Load: Save the transformed dataset back into S3 under the path:
# "data-eng-resources/se-data-folder/fish/your-name"

def load_fish_data(df, bucket, key):

    s3_client = boto3.client('s3')

    content = df.to_csv(index=False)

    response = s3_client.put_object(Bucket=bucket, Key=key, Body=content)

    return response

print(load_fish_data(df, "data-eng-resources", "se-data-folder/fish/khadar"))