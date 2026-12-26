  # The release script owns code and configuration after the first deploy.
  lifecycle { ignore_changes = [filename, source_code_hash, environment] }
