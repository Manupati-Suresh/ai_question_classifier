# Changelog

All notable changes to the AI Question Classifier project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Comprehensive Streamlit web application
- Multi-provider AI support (Mistral AI, OpenAI)
- Interactive analytics dashboard
- Batch processing capabilities
- Real-time confidence scoring
- CSV export functionality
- Docker deployment support
- Comprehensive test suite

## [1.0.0] - 2025-01-15

### Added
- Initial release of AI Question Classifier
- Basic question classification (factual, opinion, math)
- Rule-based classification system
- Command-line interface
- Math expression evaluation
- Basic API server with Flask
- Environment variable configuration
- Comprehensive documentation

### Features
- **Core Classification**: Intelligent categorization of questions
- **Math Processing**: Automatic calculation of mathematical expressions
- **API Integration**: Support for OpenAI and Mistral AI APIs
- **Fallback System**: Rule-based classification when APIs unavailable
- **Interactive CLI**: User-friendly command-line interface
- **REST API**: HTTP endpoints for integration
- **Batch Processing**: Handle multiple questions simultaneously
- **Export Options**: CSV download for results
- **Analytics**: Usage statistics and performance metrics

### Technical Details
- Python 3.7+ compatibility
- Streamlit web framework
- Plotly visualizations
- Docker containerization
- Comprehensive error handling
- Modular architecture
- Extensive test coverage

### Documentation
- Complete setup instructions
- API documentation
- Deployment guides
- Contributing guidelines
- Usage examples
- Troubleshooting guide

## [0.9.0] - 2025-01-10 (Beta)

### Added
- Beta version with core functionality
- Basic web interface
- AI provider integration
- Initial test suite

### Changed
- Improved classification accuracy
- Enhanced error handling
- Better user interface

### Fixed
- Math expression parsing issues
- API timeout handling
- Memory usage optimization

## [0.5.0] - 2025-01-05 (Alpha)

### Added
- Alpha release for testing
- Basic classification logic
- Simple command-line interface
- Initial documentation

### Known Issues
- Limited AI provider support
- Basic error handling
- Minimal test coverage

---

## Version History Summary

- **v1.0.0**: Full-featured release with web app
- **v0.9.0**: Beta with improved functionality
- **v0.5.0**: Alpha release for early testing

## Upgrade Guide

### From v0.9.0 to v1.0.0
1. Install new dependencies: `pip install -r requirements.txt`
2. Update environment variables (see .env.example)
3. Run database migrations (if applicable)
4. Update deployment configuration

### From v0.5.0 to v0.9.0
1. Update Python dependencies
2. Migrate configuration files
3. Update API endpoints

## Breaking Changes

### v1.0.0
- API endpoint structure changed
- Configuration file format updated
- Some function signatures modified

### v0.9.0
- Command-line argument format changed
- Environment variable names updated

## Migration Notes

### Configuration Migration
Old format:
```bash
API_KEY=your_key_here
```

New format:
```bash
MISTRAL_API_KEY=your_mistral_key
OPENAI_API_KEY=your_openai_key
```

### API Changes
Old endpoint:
```
POST /classify_question
```

New endpoint:
```
POST /classify
```

## Future Roadmap

### v1.1.0 (Planned)
- [ ] Additional AI providers
- [ ] Enhanced analytics
- [ ] Mobile-responsive design
- [ ] Performance optimizations

### v1.2.0 (Planned)
- [ ] User authentication
- [ ] Question history persistence
- [ ] Advanced batch processing
- [ ] API rate limiting

### v2.0.0 (Future)
- [ ] Machine learning model training
- [ ] Custom classification types
- [ ] Multi-language support
- [ ] Enterprise features

## Support

For questions about specific versions or upgrade assistance:
- Check the documentation
- Open a GitHub issue
- Contact the maintainers

## Contributors

Thanks to all contributors who made these releases possible:
- [Your Name] - Initial development and maintenance
- [Contributor Name] - Feature additions and bug fixes
- [Community] - Testing and feedback

---

*This changelog is automatically updated with each release.*