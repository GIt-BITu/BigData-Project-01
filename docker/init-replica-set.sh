#!/usr/bin/env bash
set -euo pipefail

echo "Waiting for MongoDB members to accept connections..."
until mongosh --host mongo1 --quiet --eval 'db.adminCommand({ ping: 1 }).ok === 1' | grep -qx 'true'; do
  sleep 2
done

if mongosh --host mongo1 --quiet --eval 'try { rs.status().ok === 1 } catch (error) { false }' | grep -qx 'true'; then
  echo "Replica set fitpulse-rs is already initialized."
  exit 0
fi

echo "Initializing replica set fitpulse-rs..."
mongosh --host mongo1 --eval '
  rs.initiate({
    _id: "fitpulse-rs",
    members: [
      { _id: 0, host: "mongo1:27017", priority: 2 },
      { _id: 1, host: "mongo2:27017" },
      { _id: 2, host: "mongo3:27017" }
    ]
  })
'

echo "Replica set fitpulse-rs initialization request completed."

