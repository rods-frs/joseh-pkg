import logging

class JosehPkgError(Exception):
    def __init__(self, message, _logger):
        super().__init__(message)
        if _logger:
            _logger.error(message)

class NLPError(JosehPkgError):
    _logger = logging.getLogger("NLP")
    def __init__(self, message):
        super().__init__(message, self._logger)

class InvalidCommand(NLPError):
    pass

class NoNounDetected(NLPError):
    pass

class BackendError(JosehPkgError):
    _logger = logging.getLogger("BE")
    def __init__(self, message):
        super().__init__(message, self._logger)

class ProgramNotFound(BackendError):
    pass

class FlatpakError(JosehPkgError):
    _logger = logging.getLogger("FLAT")
    def __init__(self, message):
        super().__init__(message, self._logger)

