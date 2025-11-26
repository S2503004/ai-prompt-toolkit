#!/bin/bash
# Run example: requires backend running on localhost:8000
set -e
curl -s -X POST http://localhost:8000/v1/prompt/eval -H "Content-Type: application/json" -d '{"prompt":"Write a friendly, detailed onboarding email to a new developer.","metadata":{}}' | jq
