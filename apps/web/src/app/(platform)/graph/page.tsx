import { Header } from "@/components/layout/header";
import { Card, CardContent } from "@/components/ui/card";

export default function GraphPage() {
  return (
    <>
      <Header
        title="Relationship Graph"
        description="Visualize entity connections and correlations"
      />
      <main className="flex flex-1 items-center justify-center p-6">
        <Card className="max-w-md text-center">
          <CardContent className="py-16">
            <p className="text-lg font-semibold">Neo4j Graph Engine</p>
            <p className="mt-2 text-sm text-muted">
              Relationship visualization will render here once Neo4j is
              connected and investigations produce graph nodes.
            </p>
          </CardContent>
        </Card>
      </main>
    </>
  );
}
