# Simple Service Storage (S3)

## Intro
Amazon Simple Storage Service (S3) is an object storage service provided by AWS. It allows users to store and retrieve data from anywhere on the internet using a highly scalable and durable system.

S3 stores data as objects inside buckets, where each object consists of the data itself, metadata, and a unique key


## Use Case

S3 is commonly used for:

    - Storing raw and processed data for data engineering pipelines
    - Hosting static websites (HTML, CSS, JavaScript)
    - Backing up files and system data
    - Storing logs and application outputs
    - Serving media files such as images, videos, and documents
    - Data lakes for analytics and machine learning workloads

In a data engineering context, S3 is often used as the storage layer in ETL pipelines, where data is landed before transformation or analysis.


## Advantages

- Highly scalable (stores virtually unlimited data)
- Highly durable (designed for 99.999999999% durability)
- Pay-as-you-go pricing model
- Easy integration with other AWS services (Lambda, Glue, Athena, etc.)
- Multiple storage classes for cost optimisation
- Accessible via API from anywhere

## Disadvantages

- Costs can increase significantly with large data volumes
- Data transfer (egress) can become expensive
- Requires careful access control (IAM permissions) to avoid security risks
- Eventual consistency in some edge cases (though improved over time)
- Not suitable for low-latency transactional databases

## Costs

S3 pricing is based on three main factors:

    - Storage: You pay for the amount of data stored per month (GB/month)
    - Requests: Small charges for operations like PUT, GET, LIST
    - Data transfer (egress): Costs apply when data is moved out of S3, especially outside AWS or to different regions