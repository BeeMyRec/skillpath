# === Stage 76: Add graceful keyboard interrupt handling in the CLI entry point ===
# Project: SkillPath
try:
    main()
except KeyboardInterrupt:
    print()
    print("SkillPath: interrupted. Goodbye!")
    sys.exit(0)
