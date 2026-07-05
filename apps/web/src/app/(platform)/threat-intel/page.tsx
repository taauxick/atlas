import { Header } from "@/components/layout/header";
import { Card, CardContent } from "@/components/ui/card";

export default function ThreatIntelPage() {
  return (
    <>
      <Header title="Threat Intelligence" description="Feeds, IOCs, and threat actor data" />
      <main className="flex flex-1 items-center justify-center p-6">
        <Card className="max-w-md text-center">
          <CardContent className="py-16">
            <p className="text-lg font-semibold">Threat Intel Hub</p>
            <p className="mt-2 text-sm text-muted">
              OpenCTI integration and threat feed correlation coming in the
              next module phase.
            </p>
          </CardContent>
        </Card>
      </main>
    </>
  );
}
