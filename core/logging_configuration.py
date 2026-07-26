import logging

def configure_logging():
    global main_logger, toolbox_logger, nlp_logger, session_logger
    #//main logger
    main_logger = logging.getLogger("main")
    main_logger.setLevel(logging.DEBUG)
    main_formatter = logging.Formatter("[MAIN] %(message)s")
    main_handler = logging.StreamHandler()
    main_handler.setFormatter(main_formatter) 
    main_logger.addHandler(main_handler)  

    #//universal logger formating
    universal_tormatter = logging.Formatter("%(asctime)s [%(levelname)s] %(name)s: %(message)s",datefmt="%Y-%m-%d %H:%M:%S")
    universal_handler = logging.StreamHandler()
    universal_handler.setFormatter(universal_tormatter)

    #//toolbox logger
    toolbox_logger = logging.getLogger("TB")
    toolbox_logger.setLevel(logging.DEBUG)
    #toolbox_logger.addHandler(logging.FileHandler("/usr/local/lib/josehpkg/core/logs/toolbox.log"))
    toolbox_logger.addHandler(universal_handler)
    toolbox_logger.propagate = False

    #//model logger
    nlp_logger = logging.getLogger("NLP")
    nlp_logger.setLevel(logging.DEBUG)
    #nlp_logger.addHandler(logging.FileHandler("/usr/local/lib/josehpkg/core/logs/nlp.log"))
    nlp_logger.addHandler(universal_handler)
    nlp_logger.propagate = False

    #//builtincommands logger
    bic_logger = logging.getLogger("BIC")
    bic_logger.setLevel(logging.DEBUG)
    #bic_logger.addHandler(logging.FileHandler("/usr/local/lib/josehpkg/core/logs/bic.log"))
    bic_logger.addHandler(universal_handler)
    bic_logger.propagate = False

    #//session logger
    session_logger = logging.getLogger("SESSION")
    session_logger.setLevel(logging.DEBUG)
    #session_logger.addHandler(logging.FileHandler("/usr/local/lib/josehpkg/core/logs/session.log"))
    session_logger.addHandler(universal_handler)
    session_logger.propagate = False

    #//credentialChecker logger
    cre_logger = logging.getLogger("CRE")
    cre_logger.setLevel(logging.DEBUG)
    #cre_logger.addHandler(logging.FileHandler("/usr/local/lib/josehpkg/core/logs/cre.log"))
    cre_logger.addHandler(universal_handler)
    cre_logger.propagate = False

    #//flatpak logger
    flatpak_logger = logging.getLogger("FLAT")
    flatpak_logger.setLevel(logging.DEBUG)
    flatpak_logger.addHandler(universal_handler)
    flatpak_logger.propagate = False

def disable_debug_mode():
    main_logger.setLevel(logging.INFO)
    #toolbox_logger.setLevel(logging.INFO)
    nlp_logger.setLevel(logging.INFO)
    flatpak_logger.setLevel(logging.INFO)
    #bic_logger.setLevel(logging.INFO)
    #session_logger.setLevel(logging.INFO)
    #cre_logger.setLevel(logging.INFO)