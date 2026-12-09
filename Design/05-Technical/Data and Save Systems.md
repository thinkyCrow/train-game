---
type: technical
status: draft
stage: production
solo-essential: false
tags: [gdd/technical, gdd/data]
created:
---

# Data and Save Systems

## Static game data
Format (ScriptableObjects, DataAssets, JSON, CSV), schema, validation, hot-reload.

## Save data
- What is saved:
- When it is saved (autosave triggers, checkpoints, manual):
- Format and location (local, cloud, server):
- Versioning and migration between game versions:
- Corruption handling and backups:

## Save schema
```json
{
  "version": 1,
  "player": {},
  "world": {}
}
```

## Settings and profile data

## Cloud sync and conflict resolution

## Security and cheating
Client trust, encryption, tamper detection.

## Privacy and compliance
Personal data stored, retention. See [[Game Projects/Railroad Game/07-Business/Legal and Licensing|Legal and Licensing]].

Related: [[Game Projects/Railroad Game/05-Technical/Technical Design Document|Technical Design Document]], [[Game Projects/Railroad Game/05-Technical/Networking|Networking]]
