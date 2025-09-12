# Changelog

All notable changes to this project will be documented in this file.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.0.0/) and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [2.3.0] - 2025-09-12

### Features
- **scheduler**: add round-robin dispatch (#101)

### Bug Fixes
- **worker**: handle empty payload frames (#108)

## [2.2.0] - 2025-07-18

### Features
- **storage**: add checkpoint compaction (#94)

### Performance
- **worker**: reuse frame buffers (#96)
