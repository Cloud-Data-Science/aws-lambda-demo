"""
AWS Lambda Function Demo - User Data Processor
This Lambda function processes user data from S3 and stores results in DynamoDB.
Contains deprecated packages that BobGuard will detect and fix.
"""

import json
import boto3
from datetime import datetime

# Initialize AWS clients
s3_client = boto3.client('s3')
dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('UserData')


def lambda_handler(event, context):
    """
    Main Lambda handler function
    Processes S3 events and stores user data in DynamoDB
    """
    
    try:
        # Parse S3 event
        bucket = event['Records'][0]['s3']['bucket']['name']
        key = event['Records'][0]['s3']['object']['key']
        
        # Download file from S3
        response = s3_client.get_object(Bucket=bucket, Key=key)
        file_content = response['Body'].read().decode('utf-8')
        
        # Parse JSON data
        user_data = json.loads(file_content)
        
        # Process each user record
        processed_count = 0
        for user in user_data.get('users', []):
            # Validate user data
            if not validate_user(user):
                continue
            
            # Enrich user data
            enriched_user = enrich_user_data(user)
            
            # Store in DynamoDB
            store_user(enriched_user)
            processed_count += 1
        
        return {
            'statusCode': 200,
            'body': json.dumps({
                'message': f'Successfully processed {processed_count} users',
                'bucket': bucket,
                'key': key,
                'timestamp': datetime.now().isoformat()
            })
        }
        
    except Exception as e:
        print(f"Error processing Lambda event: {str(e)}")
        return {
            'statusCode': 500,
            'body': json.dumps({
                'error': str(e),
                'timestamp': datetime.now().isoformat()
            })
        }


def validate_user(user):
    """Validate user data structure"""
    required_fields = ['user_id', 'email', 'name']
    return all(field in user for field in required_fields)


def enrich_user_data(user):
    """Add metadata and computed fields to user data"""
    user['processed_at'] = datetime.now().isoformat()
    user['status'] = 'active'
    
    # Calculate user score based on activity
    user['score'] = calculate_user_score(user)
    
    return user


def calculate_user_score(user):
    """Calculate user engagement score"""
    score = 0
    
    # Add points for profile completeness
    if user.get('phone'):
        score += 10
    if user.get('address'):
        score += 10
    if user.get('preferences'):
        score += 20
    
    # Add points for activity
    activity_count = user.get('activity_count', 0)
    score += min(activity_count * 5, 50)
    
    return score


def store_user(user):
    """Store user data in DynamoDB"""
    try:
        table.put_item(Item=user)
        print(f"Stored user: {user['user_id']}")
    except Exception as e:
        print(f"Error storing user {user.get('user_id')}: {str(e)}")
        raise


def get_user_by_id(user_id):
    """Retrieve user from DynamoDB by ID"""
    try:
        response = table.get_item(Key={'user_id': user_id})
        return response.get('Item')
    except Exception as e:
        print(f"Error retrieving user {user_id}: {str(e)}")
        return None


def update_user_status(user_id, new_status):
    """Update user status in DynamoDB"""
    try:
        table.update_item(
            Key={'user_id': user_id},
            UpdateExpression='SET #status = :status, updated_at = :timestamp',
            ExpressionAttributeNames={'#status': 'status'},
            ExpressionAttributeValues={
                ':status': new_status,
                ':timestamp': datetime.now().isoformat()
            }
        )
        print(f"Updated user {user_id} status to {new_status}")
    except Exception as e:
        print(f"Error updating user {user_id}: {str(e)}")
        raise

# Made with Bob
