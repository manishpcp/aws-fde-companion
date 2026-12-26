    no_reject = <<-CEDAR
      forbid(principal is AgentCore::IamEntity,
        action == AgentCore::Action::"claims___record_decision",
        resource == ${local.gateway})
      when { context.input.decision == "rejected" };
    CEDAR
