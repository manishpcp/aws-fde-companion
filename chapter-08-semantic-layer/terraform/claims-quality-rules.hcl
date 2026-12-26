    claims = <<-DQDL
      Rules = [
        IsPrimaryKey "claim_id",
        ColumnValues "claim_type" in ["damaged", "lost", "delayed", "shortage"],
        ColumnValues "amount_inr" > 0,
        ReferentialIntegrity "shipment_id,customer_id" "shipments.{shipment_id,customer_id}" = 1.0,
        CustomSql "select count(*) from primary p join shipments s on p.shipment_id = s.shipment_id where p.amount_inr > s.declared_value_inr" = 0
      ]
    DQDL
