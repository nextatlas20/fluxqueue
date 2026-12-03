# Changelog

All notable changes to this project will be documented in this file.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.0.0/) and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [2.4.0] - 2025-11-20

### Breaking Changes
- **cli**: replace --queue flag with subcommands (#155)
- **storage**: always fsync checkpoint metadata (#180)
- **worker**: close sockets on shutdown (#173)

### Features
- **backpressure**: add adaptive rate limiter (#142)
- **core**: add per-tenant quotas (#177)
- **metrics**: expose queue depth gauge (#168)

### Bug Fixes
- **scheduler**: prevent duplicate dispatch on retry (#147)

### Performance
- **backpressure**: cache limiter token buckets (#183)
- **worker**: batch result acknowledgements (#158)

### Refactoring
- **storage**: extract sqlite adapter (#161)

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
